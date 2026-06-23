from sqlalchemy import Boolean
from sqlalchemy.orm import Mapped, mapped_column

class BotBaseSettingsModel:
    is_moderation_enabled: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")