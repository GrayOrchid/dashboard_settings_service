from typing import Type, TypeVar, Generic, Optional, Sequence
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from core import BaseRepository

T = TypeVar("T")

class BotBaseRepository(BaseRepository, Generic[T]):
    def __init__(self, db: AsyncSession, model: Type[T]):
        super().__init__(db)
        self.model = model

    async def get_by_server_id(self, server_id: str) -> Optional[T]:
        query = select(self.model).where(self.model.server_id == server_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self) -> Sequence[T]:
        result = await self.db.execute(select(self.model))
        return result.scalars().all()

    async def create(self, **kwargs) -> T:
        new_obj = self.model(**kwargs)
        self.db.add(new_obj)
        return new_obj

    async def update(self, server_id: str, update_data: dict) -> Optional[T]:
        stmt = (
            update(self.model)
            .where(self.model.server_id == server_id)
            .values(**update_data)
            .returning(self.model)
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()