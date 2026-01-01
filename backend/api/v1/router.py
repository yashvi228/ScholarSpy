from fastapi import APIRouter
from api.v1.routes import auth, users, scholarships

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(scholarships.router)

