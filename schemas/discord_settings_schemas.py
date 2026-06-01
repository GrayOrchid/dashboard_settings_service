from pydantic import BaseModel, Field
from typing import Optional

class DiscordBotSettingsBase(BaseModel):
    prefix: str = Field(default="!", max_length=10)
    welcome_message: str = Field(default="Привет!", max_length=500)
    is_moderation_enabled: bool = Field(default=True)
    logs_channel_id: Optional[str] = Field(default=None, max_length=50)

class DiscordBotSettingsResponse(DiscordBotSettingsBase):
    id: int
    server_id: str
    owner_id: str

    class Config:
        from_attributes = True

class DiscordBotSettingsUpdate(BaseModel):
    prefix: Optional[str] = Field(None, max_length=10)
    welcome_message: Optional[str] = Field(None, max_length=500)
    is_moderation_enabled: Optional[bool] = None
    logs_channel_id: Optional[str] = Field(None, max_length=50)