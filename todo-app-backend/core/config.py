from pydantic_settings import BaseSettings
from pydantic import BaseModel
from enum import Enum

import os
from dotenv import load_dotenv

load_dotenv() 

class BD(BaseModel):
    POSTGRES_USER: str = os.getenv("POSTGRES_USER")
    POSTGRES_HOST: str = os.getenv("POSTGRES_HOST")
    POSTGRES_PASSWORD: str  = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DB: str  = os.getenv("POSTGRES_DB")
    PORT: int = os.getenv("POSTGRES_PORT")


class Middleware(BaseModel):
    origins: list[str] = ["http://localhost:3000"]
    credentials: bool = True
    methods: list[str] = ["*"]
    headers: list[str] = ["*"]

class Prefix(BaseModel):
    task: str = "/tasks"
    category: str =  "/categories"

class Tag(BaseModel):
    task: list[str] = ["Task"]
    category: list[str] = ["Category"]



class Api(BaseModel):
    prefix: Prefix = Prefix() 
    tags: Tag = Tag()

class KeyCache(BaseModel):
    task: str = "key.task"
    category: str = "cey.category"

class Redis(BaseModel):
    REDIS_HOST: str = os.getenv("REDIS_HOST")
    PORT: int = os.getenv("REDIS_PORT")
    key_cache: KeyCache = KeyCache()
    cache_ttl: int = 3600


class Settings(BaseSettings):
    db: BD =  BD()
    middleware: Middleware = Middleware()
    api: Api = Api()
    redis: Redis = Redis()



settings = Settings()
