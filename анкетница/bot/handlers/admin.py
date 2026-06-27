from aiogram import Router
from aiogram.types import Message
from bot.config import TARGET_CHAT_ID
from bot.database import get_session
from bot.filters.admin_filter import AdminFilter
from bot.services.profile_service import ProfileService
from bot.utils.chat_target import persist_target_chat_id

router = Router()


@router.message(AdminFilter())
async def admin_reply(message: Message) -> None:
    persist_target_chat_id(message.chat.id)
    if message.chat.id != TARGET_CHAT_ID:
        return
    if not message.reply_to_message:
        return
    original_message_id = message.reply_to_message.message_id
    async with get_session() as session:
        service = ProfileService(session)
        owner_id = await service.get_owner_by_message(original_message_id)
        if owner_id is None:
            return
        try:
            await message.bot.send_message(
                chat_id=owner_id,
                text="📨 Вам ответил владелец сервера",
                parse_mode="HTML",
            )
            await message.bot.copy_message(
                chat_id=owner_id,
                from_chat_id=message.chat.id,
                message_id=message.message_id,
            )
        except Exception:
            await message.bot.send_message(
                chat_id=message.from_user.id,
                text="Не удалось доставить ответ пользователю. Возможно, он заблокировал бота или удалил аккаунт.",
                parse_mode="HTML",
            )
