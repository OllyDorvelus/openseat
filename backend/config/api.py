from ninja import NinjaAPI
from apps.users.api.auth import router as auth_router

api = NinjaAPI(title="OpenSeat API")

api.add_router("/", auth_router)