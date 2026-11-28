from sqlalchemy.orm import Session

from repositories.task import TaskRepository
from schemas.task import (
    TasksGet, 
    TaskCreate, 
    TaskUpdata, 
)

class TaskServise:
    def __init__(self, db: Session):
        self.db = db
        self.task_repository = TaskRepository(db)


    async def get_list(self)-> list[TasksGet]:
        tasks = await self.task_repository.get_tasks_all()
        return [TasksGet(id = task.id, title=task.name, completed=task.completed) for task in tasks]


    async def create_task(self, create_task: TaskCreate) -> TasksGet:
        task = await self.task_repository.create(title=create_task.title)
        await self.db.commit()
        return TasksGet(id=task.id, title=task.name, completed=task.completed)




    async def updata_task(self, task_id: str, updata_task: TaskUpdata) -> TasksGet:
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