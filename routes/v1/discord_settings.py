from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from core.db import get_db
from services import DiscordSettingsService
from schemas import DiscordBotSettingsUpdate, DiscordBotSettingsResponse

router = APIRouter(prefix="/discord/settings", tags=["Discord Settings"])

def get_discord_service(db: AsyncSession = Depends(get_db)) -> DiscordSettingsService:
    return DiscordSettingsService(db)

@router.post("/{server_id}", response_model=DiscordBotSettingsResponse, status_code=status.HTTP_201_CREATED)
async def create_settings(
    server_id: str,
    owner_id: str,
    service: DiscordSettingsService = Depends(get_discord_service) # Магия DI
):
    return await service.create_new(server_id, owner_id) # Используем новый метод из BotBaseSettingsService

@router.get("/", response_model=List[DiscordBotSettingsResponse])
async def get_all_settings(service: DiscordSettingsService = Depends(get_discord_service)):
    return await service.get_all()

@router.get("/{server_id}", response_model=DiscordBotSettingsResponse)
async def get_settings_by_server(
    server_id: str,
    service: DiscordSettingsService = Depends(get_discord_service)
):
    return await service.get_by_server_id(server_id)

@router.patch("/{server_id}", response_model=DiscordBotSettingsResponse)
async def update_settings(
    server_id: str,
    payload: DiscordBotSettingsUpdate,
    service: DiscordSettingsService = Depends(get_discord_service)
):
    return await service.update(server_id, payload.model_dump())

