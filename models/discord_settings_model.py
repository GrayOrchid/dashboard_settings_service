from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, declarative_base

Base = declarative_base()

class DiscordBotSettings(Base):
    __tablename__ = "discord_bot_settings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    server_id: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    owner_id: Mapped[str] = mapped_column(String(50), nullable=False)
    prefix: Mapped[str] = mapped_column(String(10), default="!", server_default="!")
    welcome_message: Mapped[str] = mapped_column(String(500), default="Привет!", server_default="Привет!")
    is_moderation_enabled: Mapped[bool] = mapped_column(Boolean, default=True, server_default="1")
    logs_channel_id: Mapped[str | None] = mapped_column(String(50), nullable=True)