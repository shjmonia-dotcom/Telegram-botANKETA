from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from bot.models import Application


class ApplicationRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, message_id: int, telegram_id: int) -> Application:
        application = Application(message_id=message_id, telegram_id=telegram_id)
        self._session.add(application)
        await self._session.flush()
        return application

    async def get_owner_by_message(self, message_id: int) -> int | None:
        statement = select(Application).where(Application.message_id == message_id)
        result = await self._session.scalars(statement)
        application = result.one_or_none()
        return application.telegram_id if application else None
