from typing import Sequence, Optional
from sqlalchemy import select, update
from models import DiscordBotSettings
from .base import BaseRepository

class DiscordSettingsRepository(BaseRepository):
    async def get_by_server_id(self, server_id: str) -> Optional[DiscordBotSettings]:
        query = select(DiscordBotSettings).where(DiscordBotSettings.server_id == server_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self) -> Sequence[DiscordBotSettings]:
        query = select(DiscordBotSettings)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def create(self, server_id: str, owner_id: str) -> DiscordBotSettings:
        new_settings = DiscordBotSettings(
            server_id=server_id,
            owner_id=owner_id
        )
        self.db.add(new_settings)
        return new_settings

    async def update(self, server_id: str, update_data: dict) -> Optional[DiscordBotSettings]:
        stmt = (
            update(DiscordBotSettings)
            .where(DiscordBotSettings.server_id == server_id)
            .values(**update_data)
            .returning(DiscordBotSettings)
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()