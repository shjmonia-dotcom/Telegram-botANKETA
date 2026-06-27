from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from bot.keyboards.menu import build_main_menu
from bot.utils.chat_target import persist_target_chat_id
from bot.utils.loader import read_template

router = Router()


@router.message(Command(commands=["start"]))
async def command_start(message: Message) -> None:
    persist_target_chat_id(message.chat.id)
    greeting = read_template("greeting.txt")
    await message.answer(
        greeting,
        reply_markup=build_main_menu(),
        parse_mode="HTML",
    )
