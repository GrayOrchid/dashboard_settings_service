from typing import Sequence, Optional, List
from models import DiscordBotSettings
from .base import BaseRepository
from sqlalchemy import update, func, cast,select
from sqlalchemy.dialects.postgresql import ARRAY, VARCHAR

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
        await self.db.commit()
        return result.scalar_one_or_none()

    async def add_banwords(self, server_id: str, words: List[str]) -> Optional[DiscordBotSettings]:
        stmt = (
            update(DiscordBotSettings)
            .where(DiscordBotSettings.server_id == server_id)
            .values(
                banwords=func.array_cat(DiscordBotSettings.banwords, cast(words, ARRAY(VARCHAR)))
            )
            .returning(DiscordBotSettings)
        )
        result = await self.db.execute(stmt)
        await self.db.commit()
        return result.scalar_one_or_none()

    async def remove_banword(self, server_id: str, word: str) -> Optional[DiscordBotSettings]:
        stmt = (
            update(DiscordBotSettings)
            .where(DiscordBotSettings.server_id == server_id)
            .values(banwords=func.array_remove(DiscordBotSettings.banwords, word))
            .returning(DiscordBotSettings)
        )
        result = await self.db.execute(stmt)
        await self.db.commit()
        return result.scalar_one_or_none()