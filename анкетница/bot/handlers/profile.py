import asyncio

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from bot.config import TARGET_CHAT_ID
from bot.database import get_session
from bot.keyboards.menu import build_main_menu
from bot.keyboards.profile import build_profile_menu, build_submit_confirmation_menu
from bot.services.profile_service import ProfileService
from bot.states.profile import ProfileStates
from bot.utils.chat_target import persist_target_chat_id
from bot.utils.loader import read_template

router = Router()
PROFILE_PREFIX = "profile:"
PROFILE_FIELD_NAME = "name"
PROFILE_FIELD_MINECRAFT_NAME = "minecraft_name"
PROFILE_FIELD_AGE = "age"
PROFILE_FIELD_ABOUT = "about"
PROFILE_FIELD_USERNAME = "username"
PROFILE_ACTION_COOLDOWN_SECONDS = 2

_last_action_times: dict[int, float] = {}


def format_preview(values: dict[str, str | int]) -> str:
    about_text = values.get(PROFILE_FIELD_ABOUT, "—")
    return (
        "📋 <b>Предпросмотр анкеты</b>\n\n"
        f"👤 <b>Имя:</b>\n{values.get(PROFILE_FIELD_NAME, '—')}\n\n"
        f"🎮 <b>Minecraft:</b>\n{values.get(PROFILE_FIELD_MINECRAFT_NAME, '—')}\n\n"
        f"🎂 <b>Возраст:</b>\n{values.get(PROFILE_FIELD_AGE, '—')}\n\n"
        f"📝 <b>О себе:</b>\n{about_text}\n\n"
        "<b>Telegram:</b>\n"
        f"{values.get(PROFILE_FIELD_USERNAME, 'Без username')}"
    )


async def _check_action_cooldown(callback: CallbackQuery) -> bool:
    now = asyncio.get_running_loop().time()
    user_id = callback.from_user.id
    last_time = _last_action_times.get(user_id)
    if last_time is not None and now - last_time < PROFILE_ACTION_COOLDOWN_SECONDS:
        await callback.answer("Слишком быстро. Подождите немного и повторите.", show_alert=True)
        return False
    _last_action_times[user_id] = now
    return True


@router.callback_query(lambda callback_query: bool(callback_query.data and callback_query.data.startswith(PROFILE_PREFIX)))
async def handle_profile_menu(callback: CallbackQuery, state: FSMContext) -> None:
    if not await _check_action_cooldown(callback):
        return

    action = callback.data.removeprefix(PROFILE_PREFIX)
    if action == "menu":
        template = read_template("profile_template.txt")
        await callback.message.answer(template, reply_markup=build_profile_menu(), parse_mode="HTML")
    elif action == "fill_name":
        await callback.message.answer("Введите имя (до 32 символов):")
        await state.set_state(ProfileStates.waiting_name)
    elif action == "fill_minecraft":
        await callback.message.answer("Введите ник Minecraft (до 16 символов):")
        await state.set_state(ProfileStates.waiting_minecraft)
    elif action == "fill_age":
        await callback.message.answer("Введите возраст (10–100):")
        await state.set_state(ProfileStates.waiting_age)
    elif action == "fill_about":
        await callback.message.answer("Расскажите о себе (до 500 символов):")
        await state.set_state(ProfileStates.waiting_about)
    elif action == "preview":
        data = await state.get_data()
        preview_text = format_preview({
            PROFILE_FIELD_NAME: data.get(PROFILE_FIELD_NAME, "—"),
            PROFILE_FIELD_MINECRAFT_NAME: data.get(PROFILE_FIELD_MINECRAFT_NAME, "—"),
            PROFILE_FIELD_AGE: data.get(PROFILE_FIELD_AGE, "—"),
            PROFILE_FIELD_ABOUT: data.get(PROFILE_FIELD_ABOUT, "—"),
            PROFILE_FIELD_USERNAME: callback.from_user.username or "Без username",
        })
        await callback.message.answer(preview_text, parse_mode="HTML", reply_markup=build_profile_menu())
    elif action == "reset":
        await state.clear()
        await callback.message.answer("Анкета очищена.", reply_markup=build_profile_menu())
    elif action == "back":
        await callback.message.answer("Вы вернулись в главное меню.", reply_markup=build_main_menu())
    elif action == "cancel_submit":
        await callback.message.answer("Отправка анкеты отменена.", reply_markup=build_profile_menu())
    elif action == "edit":
        await callback.message.answer("Выберите поле, которое хотите изменить:", reply_markup=build_profile_menu())
    elif action == "confirm_submit":
        data = await state.get_data()
        if not data:
            await callback.message.answer("Сначала заполните анкету.", reply_markup=build_profile_menu())
            await callback.answer()
            return
        missing = []
        if not data.get(PROFILE_FIELD_NAME):
            missing.append("• Имя")
        if not data.get(PROFILE_FIELD_MINECRAFT_NAME):
            missing.append("• Ник Minecraft")
        if not data.get(PROFILE_FIELD_AGE):
            missing.append("• Возраст")
        if missing:
            await callback.message.answer(
                "<b>Необходимо заполнить:</b>\n\n" + "\n".join(missing),
                parse_mode="HTML",
                reply_markup=build_profile_menu(),
            )
            await callback.answer()
            return

        text = format_preview({
            PROFILE_FIELD_NAME: data[PROFILE_FIELD_NAME],
            PROFILE_FIELD_MINECRAFT_NAME: data[PROFILE_FIELD_MINECRAFT_NAME],
            PROFILE_FIELD_AGE: data[PROFILE_FIELD_AGE],
            PROFILE_FIELD_ABOUT: data.get(PROFILE_FIELD_ABOUT, "—"),
            PROFILE_FIELD_USERNAME: callback.from_user.username or "Без username",
        })
        await callback.message.answer(
            "<b>Подтвердите отправку анкеты:</b>\n\n" + text,
            parse_mode="HTML",
            reply_markup=build_submit_confirmation_menu(),
        )
        await callback.answer()
        return
    elif action == "submit":
        data = await state.get_data()
        if not data:
            await callback.message.answer("Сначала заполните анкету.", reply_markup=build_profile_menu())
            await callback.answer()
            return
        missing = []
        if not data.get(PROFILE_FIELD_NAME):
            missing.append("• Имя")
        if not data.get(PROFILE_FIELD_MINECRAFT_NAME):
            missing.append("• Ник Minecraft")
        if not data.get(PROFILE_FIELD_AGE):
            missing.append("• Возраст")
        if missing:
            await callback.message.answer(
                "<b>Необходимо заполнить:</b>\n\n" + "\n".join(missing),
                parse_mode="HTML",
            )
            await callback.answer()
            return

        text = format_preview({
            PROFILE_FIELD_NAME: data[PROFILE_FIELD_NAME],
            PROFILE_FIELD_MINECRAFT_NAME: data[PROFILE_FIELD_MINECRAFT_NAME],
            PROFILE_FIELD_AGE: data[PROFILE_FIELD_AGE],
            PROFILE_FIELD_ABOUT: data.get(PROFILE_FIELD_ABOUT, "—"),
            PROFILE_FIELD_USERNAME: callback.from_user.username or "Без username",
        })

        try:
            async with get_session() as session:
                service = ProfileService(session)
                await service.save_profile(
                    telegram_id=callback.from_user.id,
                    username=callback.from_user.username,
                    first_name=data[PROFILE_FIELD_NAME],
                    minecraft_name=data[PROFILE_FIELD_MINECRAFT_NAME],
                    age=int(data[PROFILE_FIELD_AGE]),
                    about=data.get(PROFILE_FIELD_ABOUT, "—"),
                )
                persist_target_chat_id(TARGET_CHAT_ID)
                sent = await callback.bot.send_message(chat_id=TARGET_CHAT_ID, text=text, parse_mode="HTML")
                await service.save_application(message_id=sent.message_id, telegram_id=callback.from_user.id)
        except Exception as exc:
            await callback.message.answer(
                "Не удалось отправить анкету. Попробуйте позже или свяжитесь с поддержкой.",
                reply_markup=build_profile_menu(),
            )
            await callback.answer()
            return

        await state.clear()
        await callback.message.answer("Анкета отправлена владельцу сервера.", reply_markup=build_main_menu())
    await callback.answer()


async def _validate_and_store(message: Message, state: FSMContext, field: str, value: str | int) -> None:
    await state.update_data(**{field: value})
    await state.set_state(None)
    await message.answer("Значение сохранено.", reply_markup=build_profile_menu())


@router.message(ProfileStates.waiting_name)
async def process_name(message: Message, state: FSMContext) -> None:
    text = message.text.strip()
    if not text or len(text) > 32:
        await message.answer("Имя должно быть от 1 до 32 символов.")
        return
    await _validate_and_store(message, state, PROFILE_FIELD_NAME, text)


@router.message(ProfileStates.waiting_minecraft)
async def process_minecraft(message: Message, state: FSMContext) -> None:
    text = message.text.strip()
    if not text or len(text) > 16:
        await message.answer("Ник Minecraft должен содержать до 16 символов.")
        return
    await _validate_and_store(message, state, PROFILE_FIELD_MINECRAFT_NAME, text)


@router.message(ProfileStates.waiting_age)
async def process_age(message: Message, state: FSMContext) -> None:
    if not message.text or not message.text.isdigit():
        await message.answer("Возраст должен быть числом.")
        return
    age_value = int(message.text)
    if age_value < 10 or age_value > 100:
        await message.answer("Возраст должен быть от 10 до 100.")
        return
    await _validate_and_store(message, state, PROFILE_FIELD_AGE, age_value)


@router.message(ProfileStates.waiting_about)
async def process_about(message: Message, state: FSMContext) -> None:
    text = message.text.strip()
    if len(text) > 500:
        await message.answer("Поле «О себе» должно содержать до 500 символов.")
        return
    await _validate_and_store(message, state, PROFILE_FIELD_ABOUT, text or "—")


@router.message(Command(commands=["cancel"]))
async def cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Заполнение анкеты отменено.", reply_markup=build_main_menu())
