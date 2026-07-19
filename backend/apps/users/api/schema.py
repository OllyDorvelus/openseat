from ninja import Schema

class RegisterSchema(Schema):
    email: str
    password: str

class LoginSchema(Schema):
    email: str
    password: str

class GoogleAuthSchema(Schema):
    id_token: str

class TokenResponse(Schema):
    access: str
    refresh: str