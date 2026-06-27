from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from bot.database import Base


class User(Base):
    __tablename__ = "users"

    telegram_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(64), nullable=True)
    first_name = Column(String(32), nullable=False)
    minecraft_name = Column(String(16), nullable=False)
    age = Column(Integer, nullable=False)
    about = Column(String(500), nullable=False, default="—")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class Application(Base):
    __tablename__ = "applications"

    message_id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(Integer, ForeignKey("users.telegram_id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
