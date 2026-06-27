import logging
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from aiogram import Bot, Dispatcher, exceptions
from aiogram.fsm.storage.memory import MemoryStorage
from bot.config import BOT_TOKEN, LOG_LEVEL
from bot.database import init_db
from bot.handlers.start import router as start_router
from bot.handlers.profile import router as profile_router
from bot.handlers.admin import router as admin_router
from bot.middlewares.logging_middleware import LoggingMiddleware

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/bot.log",
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def register_routers(dispatcher: Dispatcher) -> None:
    dispatcher.include_router(start_router)
    dispatcher.include_router(profile_router)
    dispatcher.include_router(admin_router)


async def on_startup(bot: Bot) -> None:
    # Ensure no webhook is set (prevents TelegramConflictError when using getUpdates)
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info("Webhook deleted on startup")
    except Exception:
        logger.exception("Failed to delete webhook on startup")

    await init_db()
    logger.info("Database initialized")


async def on_error(update, exception: Exception) -> None:
    logger.exception("Unhandled exception: %s", exception)
    if isinstance(exception, exceptions.TelegramAPIError):
        logger.error("Telegram API error: %s", exception)


from aiogram.client.bot import DefaultBotProperties


def main() -> None:
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    dp.message.middleware(LoggingMiddleware())
    register_routers(dp)
    dp.errors.register(on_error)
    dp.startup.register(on_startup)
    dp.run_polling(bot)


if __name__ == "__main__":
    main()
