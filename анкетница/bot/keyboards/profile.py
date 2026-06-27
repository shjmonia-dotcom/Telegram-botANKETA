from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def build_submit_confirmation_menu() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(text="✅ Подтвердить", callback_data="profile:submit"),
        InlineKeyboardButton(text="❌ Отмена", callback_data="profile:cancel_submit"),
    )
    return keyboard.as_markup()


def build_profile_menu() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text="✏ Заполнить имя", callback_data="profile:fill_name"))
    keyboard.row(InlineKeyboardButton(text="🎮 Заполнить ник Minecraft", callback_data="profile:fill_minecraft"))
    keyboard.row(InlineKeyboardButton(text="🎂 Заполнить возраст", callback_data="profile:fill_age"))
    keyboard.row(InlineKeyboardButton(text="📝 Заполнить \"О себе\"", callback_data="profile:fill_about"))
    keyboard.row(
        InlineKeyboardButton(text="📄 Предпросмотр анкеты", callback_data="profile:preview"),
        InlineKeyboardButton(text="✏ Редактировать анкету", callback_data="profile:edit"),
    )
    keyboard.row(
        InlineKeyboardButton(text="✅ Отправить анкету", callback_data="profile:confirm_submit"),
    )
    keyboard.row(
        InlineKeyboardButton(text="❌ Очистить анкету", callback_data="profile:reset"),
        InlineKeyboardButton(text="⬅ Назад", callback_data="profile:back"),
    )
    return keyboard.as_markup()
