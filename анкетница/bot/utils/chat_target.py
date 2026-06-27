from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CHAT_TARGET_FILE = DATA_DIR / "target_chat_id.txt"


def _read_chat_id(value: str | None) -> int | None:
    if not value:
        return None
    value = value.strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        return None


def resolve_target_chat_id(env_value: int | None = None) -> int | None:
    if env_value:
        return int(env_value)

    env_chat_id = _read_chat_id(os.getenv("CHAT_ID"))
    if env_chat_id:
        return env_chat_id

    if CHAT_TARGET_FILE.exists():
        stored_value = CHAT_TARGET_FILE.read_text(encoding="utf-8").strip()
        return _read_chat_id(stored_value)

    return None


def persist_target_chat_id(chat_id: int) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    CHAT_TARGET_FILE.write_text(str(int(chat_id)), encoding="utf-8")
