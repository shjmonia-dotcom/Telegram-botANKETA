from aiogram.filters import Filter
from aiogram import types
from bot.config import ADMIN_ID


class AdminFilter(Filter):
    async def __call__(self, message: types.Message) -> bool:
        return bool(message.from_user and message.from_user.id == ADMIN_ID)
