from fastapi import APIRouter, Depends

from schemas.task import (
    TasksGet, 
    TaskCreate, 
    TaskUpdata, 
)

from services.task import TaskServise
from api.dependense import get_task_service, api


router = APIRouter(prefix=api.prefix.task, tags=api.tags.task)



@router.get("") 
async def get_tasks(task_service: TaskServise = Depends(get_task_service)) -> list[TasksGet]:
    return await task_service.get_list()

@router.post("")
async def create_task(task:TaskCreate, task_service: TaskServise = Depends(get_task_service)) -> TaskCreate:
    return await task_service.create_task(task)

    
@router.patch("/{task_id}")
async def patch_task(task_id: str, payload: TaskUpdata, task_service: TaskServise = Depends(get_task_service)) -> TaskUpdata:
    return await task_service.updata_task(task_id, payload)

@router.delete("/{task_id}")
async def delete_task(task_id: str, task_service: TaskServise = Depends(get_task_service)) -> None:
    return await task_service.delete_task(task_id)
