from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from core.db import get_db
from services import DiscordSettingsService
from schemas import DiscordBotSettingsUpdate, DiscordBotSettingsResponse,BanwordOperation

router = APIRouter(prefix="/discord/settings", tags=["Discord Settings"])


@router.post("/{server_id}", response_model=DiscordBotSettingsResponse, status_code=status.HTTP_201_CREATED)
async def create_settings(server_id: str, owner_id: str, db: AsyncSession = Depends(get_db)):
    service = DiscordSettingsService(db)
    return await service.create_new_server_settings(server_id, owner_id)


@router.get("/", response_model=List[DiscordBotSettingsResponse])
async def get_all_settings(db: AsyncSession = Depends(get_db)):
    service = DiscordSettingsService(db)
    return await service.get_all_servers_settings()


@router.get("/{server_id}", response_model=DiscordBotSettingsResponse)
async def get_settings_by_server(server_id: str, db: AsyncSession = Depends(get_db)):
    service = DiscordSettingsService(db)
    return await service.get_server_settings(server_id)


@router.patch("/{server_id}", response_model=DiscordBotSettingsResponse)
async def update_settings(server_id: str, payload: DiscordBotSettingsUpdate, db: AsyncSession = Depends(get_db)):
    service = DiscordSettingsService(db)
    return await service.update_server_settings(server_id, payload)


@router.patch("/{server_id}/banwords/add", response_model=DiscordBotSettingsResponse)
async def add_banword_endpoint(
    server_id: str,
    payload: BanwordOperation,
    db: AsyncSession = Depends(get_db)
):
    service = DiscordSettingsService(db)
    return await service.add_banwords(server_id, payload.words)

@router.patch("/{server_id}/banwords/remove", response_model=DiscordBotSettingsResponse)
async def remove_banword_endpoint(server_id: str, word: str, db: AsyncSession = Depends(get_db)):
    service = DiscordSettingsService(db)
    return await service.remove_banword(server_id, word)