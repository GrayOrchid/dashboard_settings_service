from pydantic import  Field, ConfigDict
from typing import Optional

from common import BotBaseSettingsSchema,BotBaseSettingsUpdate
from constants import  LanguageType

class DiscordBotSettingsBase(BotBaseSettingsSchema):
    language: LanguageType = Field(default=LanguageType.RU)
    prefix: str = Field(default="!", max_length=10)
    welcome_channel_id: Optional[str] = Field(None, max_length=50)
    welcome_message: str = Field(default="Привет!", max_length=500)
    logs_channel_id: Optional[str] = Field(None, max_length=50)
    autorole_id: Optional[str] = Field(None, max_length=50)
    mute_role_id: Optional[str] = Field(None, max_length=50)

class DiscordBotSettingsResponse(DiscordBotSettingsBase):
    id: int
    server_id: str
    owner_id: str
    model_config = ConfigDict(from_attributes=True, use_enum_values=True)

class DiscordBotSettingsUpdate(BotBaseSettingsUpdate):
    language: Optional[LanguageType] = None
    prefix: Optional[str] = Field(None, max_length=10)
    welcome_channel_id: Optional[str] = Field(None, max_length=50)
    welcome_message: Optional[str] = Field(None, max_length=500)
    logs_channel_id: Optional[str] = Field(None, max_length=50)
    autorole_id: Optional[str] = Field(None, max_length=50)
    mute_role_id: Optional[str] = Field(None, max_length=50)