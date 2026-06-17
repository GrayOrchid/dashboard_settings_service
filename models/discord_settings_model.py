from sqlalchemy import String, Boolean, ARRAY, Enum
from sqlalchemy.orm import Mapped, mapped_column
from constants import DEFAULT_BANWORDS, PunishmentType
from core.db import Base


class DiscordBotSettings(Base):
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

    is_moderation_enabled: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    is_banwords_enabled: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    banwords: Mapped[list[str]] = mapped_column(ARRAY(String(100)), default=DEFAULT_BANWORDS, server_default="{}")
    banword_punishment: Mapped[PunishmentType] = mapped_column(
        Enum(PunishmentType, native_enum=False),
        default=PunishmentType.WARN,
        server_default="warn"
    )