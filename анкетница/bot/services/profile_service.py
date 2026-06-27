from sqlalchemy.ext.asyncio import AsyncSession
from bot.repositories.user_repository import UserRepository
from bot.repositories.application_repository import ApplicationRepository


class ProfileService:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self._user_repo = UserRepository(session)
        self._application_repo = ApplicationRepository(session)

    async def save_profile(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str,
        minecraft_name: str,
        age: int,
        about: str,
    ) -> None:
        await self._user_repo.create_or_update(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            minecraft_name=minecraft_name,
            age=age,
            about=about,
        )
        await self._session.commit()

    async def save_application(self, message_id: int, telegram_id: int) -> None:
        await self._application_repo.create(message_id=message_id, telegram_id=telegram_id)
        await self._session.commit()

    async def get_owner_by_message(self, message_id: int) -> int | None:
        return await self._application_repo.get_owner_by_message(message_id)
