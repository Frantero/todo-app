from sqlalchemy.orm import Session


from core.config import settings
from repositories.task import TaskRepository
from cache.reds import Cache
from schemas.task import (
    TasksGet, 
    TaskCreate, 
    TaskUpdata, 
)


key_cache = settings.redis.key_cache.task

class TaskServise:
    def __init__(self, db: Session):
        self.db = db
        self.task_repository = TaskRepository(db)
        self.cache = Cache()
        


    async def get_list(self)-> list[TasksGet]:
        if (tasks := await self.cache.get_cache(key_cache)) is not None:
            return [TasksGet(id = task["id"], title=task["title"], completed=task["completed"]) for task in tasks]
            

        tasks = await self.task_repository.get_tasks_all()
        task_read = [TasksGet(id = task.id, title=task.name, completed=task.completed) for task in tasks]
        task_for_cache = [i.model_dump() for i in task_read]
        await self.cache.add_cache(key_cache, task_for_cache)
        return task_read


    async def create_task(self, create_task: TaskCreate) -> TasksGet:
        await self.cache.delete_cache(key_cache)
        task = await self.task_repository.create(title=create_task.title)
        await self.db.commit()
        return TasksGet(id=task.id, title=task.name, completed=task.completed)




    async def updata_task(self, task_id: str, updata_task: TaskUpdata) -> TasksGet:
        await self.cache.delete_cache(key_cache)
        task_updata = await self.task_repository.get_by_id(task_id = task_id)
        if updata_task.title:
            task_updata.name = updata_task.title 
        if updata_task.completed is not None:
            task_updata.completed = updata_task.completed
        await self.db.commit()
        return TasksGet(id=task_updata.id, title=task_updata.name, completed=task_updata.completed)

        


    async def delete_task(self, task_id: str):
        task_delete = await self.task_repository.get_by_id(task_id)
        await self.task_repository.delete(task_delete)
        await self.db.commit()