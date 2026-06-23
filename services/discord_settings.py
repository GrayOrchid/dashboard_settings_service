from fastapi import HTTPException, status
from typing import Sequence, List
from sqlalchemy.ext.asyncio import AsyncSession

from common import BotBaseSettingsService
from repositories import DiscordSettingsRepository
from models import DiscordBotSettings

class DiscordSettingsService(BotBaseSettingsService[DiscordBotSettings]):
    def __init__(self, db: AsyncSession):
        repo = DiscordSettingsRepository(db)
        super().__init__(repo)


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