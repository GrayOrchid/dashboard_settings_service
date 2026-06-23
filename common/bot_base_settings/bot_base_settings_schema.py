from pydantic import BaseModel
from typing import  Optional

class BotBaseSettingsSchema(BaseModel):
    is_moderation_enabled: bool = True


class BotBaseSettingsUpdate(BaseModel):
    is_moderation_enabled: Optional[bool] = None