from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from bot.config import DATABASE_NAME

DATABASE_URL = f"sqlite+aiosqlite:///{DATABASE_NAME}"
engine: AsyncEngine = create_async_engine(DATABASE_URL, future=True, echo=False)
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    future=True,
)
Base = declarative_base()


def get_session() -> AsyncSession:
    return AsyncSessionLocal()


async def init_db() -> None:
    from bot.models import Application, User  # noqa: F401

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
