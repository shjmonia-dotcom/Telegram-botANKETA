import logging
from aiogram import types
from aiogram.dispatcher.middlewares.base import BaseMiddleware

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        if isinstance(event, types.Message):
            user = event.from_user
            logger.info("Incoming message: user_id=%s username=%s text=%s", user.id, user.username, event.text)
        return await handler(event, data)
