from pydantic import BaseModel

class TasksGet(BaseModel):
    id: str
    title: str
    completed: bool

class TaskCreate(BaseModel):
    title: str


class TaskUpdata(BaseModel):
    title: str | None = None
    completed: bool | None = None




    