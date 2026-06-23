from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from common import BotBaseSettingsModel
from core.db import Base

class DiscordBotSettings(Base, BotBaseSettingsModel):
    __tablename__ = "discord_bot_settings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    server_id: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    owner_id: Mapped[str] = mapped_column(String(50), nullable=False)

    language: Mapped[str] = mapped_column(String(5), default="ru", server_default="ru")
    prefix: Mapped[str] = mapped_column(String(10), default="!", server_default="!")

    welcome_channel_id: Mapped[str | None] = mapped_column(String(50), nullable=True)
    welcome_message: Mapped[str] = mapped_column(String(500), default="Привет!", server_default="Привет!")
    logs_channel_id: Mapped[str | None] = mapped_column(String(50), nullable=True)
    autorole_id: Mapped[str | None] = mapped_column(String(50), nullable=True)
    mute_role_id: Mapped[str | None] = mapped_column(String(50), nullable=True)


