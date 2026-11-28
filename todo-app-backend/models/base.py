from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs

from uuid import uuid4

class Base(AsyncAttrs, DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda:str(uuid4()))