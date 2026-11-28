from fastapi import Depends
from db.session import get_session

from sqlalchemy.orm import Session
from services.task import TaskServise
from services.category import CategoryService
from core.config import settings

api = settings.api


async def get_task_service(db: Session = Depends(get_session)):
    return TaskServise(db)

async def get_category_service(db: Session = Depends(get_session)):
    return CategoryService(db)

