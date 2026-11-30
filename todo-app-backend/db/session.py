from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine

from core.config import settings

db = settings.db

url = f"postgresql+asyncpg://{db.POSTGRES_USER}:{db.POSTGRES_PASSWORD}@{db.POSTGRES_HOST}:{db.PORT}/{db.POSTGRES_DB}"

engine = create_async_engine(url, echo=True)
async_session = async_sessionmaker(engine, expire_on_commit=False)

async def get_session() -> AsyncAttrs:
    async with async_session() as session:
        yield session   

