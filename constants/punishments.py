import enum

class PunishmentType(str, enum.Enum):
    WARN = "warn"
    MUTE = "mute"
    KICK = "kick"
    BAN = "ban"

DEFAULT_BANWORDS = [
    "scam",
    "crypto-gift",
    "free-nitro"
]