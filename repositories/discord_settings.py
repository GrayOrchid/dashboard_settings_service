from typing import  Optional, List

from sqlalchemy.ext.asyncio import AsyncSession

from common import BotBaseRepository
from models import DiscordBotSettings
from sqlalchemy import update, func, cast
from sqlalchemy.dialects.postgresql import ARRAY, VARCHAR

class DiscordSettingsRepository(BotBaseRepository[DiscordBotSettings]):
    def __init__(self, db: AsyncSession):
        super().__init__(db, DiscordBotSettings)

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