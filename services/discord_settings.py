from fastapi import HTTPException, status
from typing import Sequence, List
from sqlalchemy.ext.asyncio import AsyncSession

from repositories import DiscordSettingsRepository
from models import DiscordBotSettings
from schemas import DiscordBotSettingsUpdate

class DiscordSettingsService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.repo = DiscordSettingsRepository(db)

    async def create_new_server_settings(self, server_id: str, owner_id: str) -> DiscordBotSettings:
        existing_settings = await self.repo.get_by_server_id(server_id)
        if existing_settings:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Настройки для сервера {server_id} уже существуют."
            )

        new_settings = await self.repo.create(server_id, owner_id)
        await self.repo.commit()
        await self.repo.refresh(new_settings)
        return new_settings

    async def get_all_servers_settings(self) -> Sequence[DiscordBotSettings]:
        return await self.repo.get_all()

    async def get_server_settings(self, server_id: str) -> DiscordBotSettings:
        server_settings = await self.repo.get_by_server_id(server_id)
        if not server_settings:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Настройки для сервера {server_id} не найдены."
            )
        return server_settings

    async def update_server_settings(self, server_id: str, payload: DiscordBotSettingsUpdate) -> DiscordBotSettings:
        update_data = payload.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Вы не передали ни одного поля для изменения"
            )

        updated_settings = await self.repo.update(server_id, update_data)
        if not updated_settings:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Настройки для сервера {server_id} не найдены. Сначала нужно вызвать POST."
            )

        await self.repo.commit()
        return updated_settings

    async def add_banwords(self, server_id: str, words: List[str]) -> DiscordBotSettings:
        updated = await self.repo.add_banwords(server_id, words)
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Сервер не найден")
        return updated

    async def remove_banword(self, server_id: str, word: str) -> DiscordBotSettings:
        updated = await self.repo.remove_banword(server_id, word)
        if not updated:
            raise HTTPException(status_code=404, detail="Сервер не найден")
        return updated