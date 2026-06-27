from sqlalchemy.ext.asyncio import AsyncSession
from bot.models import User


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, telegram_id: int) -> User | None:
        return await self._session.get(User, telegram_id)

    async def create_or_update(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str,
        minecraft_name: str,
        age: int,
        about: str,
    ) -> User:
        user = await self.get_by_id(telegram_id)
        if user is None:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                minecraft_name=minecraft_name,
                age=age,
                about=about,
            )
            self._session.add(user)
        else:
            user.username = username
            user.first_name = first_name
            user.minecraft_name = minecraft_name
            user.age = age
            user.about = about
        await self._session.flush()
        return user
