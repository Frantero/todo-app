from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


import uvicorn
from contextlib import asynccontextmanager


from db.session import engine
from models.base import Base
from core.config import settings

from api.routers.task import router as task_router
from api.routers.category import router as category_router

@asynccontextmanager     
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    

app = FastAPI(lifespan=lifespan)
app.include_router(task_router)
app.include_router(category_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.middleware.origins,
    allow_credentials=settings.middleware.credentials,
    allow_methods=settings.middleware.methods,
    allow_headers=settings.middleware.headers,
)


if "__main__" == __name__:
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True) 