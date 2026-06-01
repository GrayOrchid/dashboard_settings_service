from fastapi import APIRouter
from .discord_settings import router as settings_router

v1_router = APIRouter(prefix="/v1")

v1_router.include_router(settings_router)