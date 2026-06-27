from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.config import SUPPORT_USERNAME


def build_main_menu() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(text="📨 Связаться", url=f"https://t.me/{SUPPORT_USERNAME.lstrip('@')}")
    )
    keyboard.row(
        InlineKeyboardButton(text="📋 Анкета", callback_data="profile:menu")
    )
    return keyboard.as_markup()
