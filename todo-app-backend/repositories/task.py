from sqlalchemy import select
from sqlalchemy.orm import Session

from models.task import Task

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    async def get_tasks_all(self) -> list[Task]:
        result = await self.db.scalars(select(Task))
        return result.all()

    async def get_by_id(self, task_id: str) -> Task:
        return await self.db.get(Task, task_id)

    async def create(self, title: str) -> Task:
        new_task = Task(name = title, completed = False)
        self.db.add(new_task)
        return new_task


    async def delete(self, task: Task) -> None:
        await self.db.delete(task)


    

        
    

