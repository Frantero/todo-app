from sqlalchemy import String, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from models.base import Base


class Task(Base):
    __tablename__ = "tasks"

    name: Mapped[str] = mapped_column(String(50))
    completed : Mapped[bool] = mapped_column(Boolean, default=False)

