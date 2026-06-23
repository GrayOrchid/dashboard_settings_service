from typing import TypeVar, Generic,  Sequence
from fastapi import HTTPException, status

from common.bot_base_settings.bot_base_settings_model import BotBaseSettingsModel
from common.bot_base_settings.bot_base_settings_repository import BotBaseRepository

T = TypeVar("T", bound=BotBaseSettingsModel)


class BotBaseSettingsService(Generic[T]):
    def __init__(self, repo: BotBaseRepository[T]):
        self.repo = repo

    async def create_new(self, server_id: str, owner_id: str) -> T:
        existing = await self.repo.get_by_server_id(server_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Настройки для сервера {server_id} уже существуют."
            )

        new_settings = await self.repo.create(server_id=server_id, owner_id=owner_id)
        await self.repo.commit()
        await self.repo.refresh(new_settings)
        return new_settings

    async def get_by_server_id(self, server_id: str) -> T:
        settings = await self.repo.get_by_server_id(server_id)
        if not settings:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Настройки для сервера {server_id} не найдены."
            )
        return settings

    async def get_all(self) -> Sequence[T]:
        return await self.repo.get_all()

    async def update(self, server_id: str, payload: dict) -> T:
        update_data = {k: v for k, v in payload.items() if v is not None}

        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Вы не передали ни одного поля для изменения"
            )

        updated_settings = await self.repo.update(server_id, update_data)
        if not updated_settings:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Настройки для сервера {server_id} не найдены."
            )

        await self.repo.commit()
        return updated_settings