import os
from pathlib import Path
from dotenv import load_dotenv
from bot.utils.chat_target import resolve_target_chat_id

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"
if not ENV_PATH.exists():
    ENV_PATH = BASE_DIR.parent / ".env"
load_dotenv(ENV_PATH)

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "@support").strip()
DATABASE_NAME = os.getenv("DATABASE_NAME", "bot_database.sqlite").strip()
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


def _get_int_env(name: str, default: int) -> int:
    value = os.getenv(name, "").strip()
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        raise ValueError(f"{name} must be an integer in .env") from None


ADMIN_ID = _get_int_env("ADMIN_ID", 0)
CHAT_ID = _get_int_env("CHAT_ID", 0)
TARGET_CHAT_ID = resolve_target_chat_id(CHAT_ID)

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN must be set in .env")

if not ADMIN_ID:
    raise ValueError("ADMIN_ID must be set in .env")

if not TARGET_CHAT_ID:
    raise ValueError("CHAT_ID must be set in .env or the bot must be added to a chat first")
