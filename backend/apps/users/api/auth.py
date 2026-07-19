from django.urls import path
from ninja import Router
from ninja.errors import HttpError
from django.contrib.auth import authenticate
from apps.users.api.schema import TokenResponse, RegisterSchema, LoginSchema
from ninja_jwt.tokens import RefreshToken
from apps.users.models import CustomUser
from django.db import IntegrityError

router = Router()

def issue_tokens(user):
    refresh = RefreshToken.for_user(user)
    return {"access": str(refresh.access_token), "refresh": str(refresh)}


@router.post("/register", response=TokenResponse)
def register(request, payload: RegisterSchema):
    try:
        user = CustomUser.objects.create_user(
            email=payload.email,
            password=payload.password,
        )
        return issue_tokens(user)
    except IntegrityError:
        raise HttpError("400", "User with email already exist")


@router.post("/login", response=TokenResponse)
def login(request, payload: LoginSchema):
    user = authenticate(request, username=payload.email, password=payload.password)
    if not user:
        raise HttpError(401, "Invalid credentials")
    return issue_tokens(user)