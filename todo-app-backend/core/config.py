from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str 
    origins: list[str]



def fetch_settings() -> Settings:
    return Settings(
        DATABASE_URL = "postgresql+asyncpg://todo_user:todo_password@127.0.0.1:5432/todo_db",
        origins = ["http://localhost:3000"]
    )


settings = fetch_settings()