from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from constants import PunishmentType, LanguageType

class DiscordBotSettingsBase(BaseModel):
    language: LanguageType = Field(default=LanguageType.RU)
    prefix: str = Field(default="!", max_length=10)
    welcome_channel_id: Optional[str] = Field(None, max_length=50)
    welcome_message: str = Field(default="Привет!", max_length=500)
    logs_channel_id: Optional[str] = Field(None, max_length=50)
    autorole_id: Optional[str] = Field(None, max_length=50)
    mute_role_id: Optional[str] = Field(None, max_length=50)
    is_moderation_enabled: bool = True
    is_banwords_enabled: bool = False
    banwords: List[str] = Field(default_factory=list, max_length=100)
    banword_punishment: PunishmentType = PunishmentType.WARN

class DiscordBotSettingsResponse(DiscordBotSettingsBase):
    id: int
    server_id: str
    owner_id: str
    model_config = ConfigDict(from_attributes=True, use_enum_values=True)

class DiscordBotSettingsUpdate(BaseModel):
    language: Optional[LanguageType] = None
    prefix: Optional[str] = Field(None, max_length=10)
    welcome_channel_id: Optional[str] = Field(None, max_length=50)
    welcome_message: Optional[str] = Field(None, max_length=500)
    logs_channel_id: Optional[str] = Field(None, max_length=50)
    autorole_id: Optional[str] = Field(None, max_length=50)
    mute_role_id: Optional[str] = Field(None, max_length=50)
    is_moderation_enabled: Optional[bool] = None
    is_banwords_enabled: Optional[bool] = None
    banwords: Optional[List[str]] = None
    banword_punishment: Optional[PunishmentType] = None

class BanwordOperation(BaseModel):
    words: List[str] = Field(..., min_items=1)