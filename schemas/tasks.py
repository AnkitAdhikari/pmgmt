from pydantic import BaseModel
from enum import Enum

class TaskStatus(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

class Task(BaseModel):
    title: str
    description: str
    project_id: int
    id: int | None = None
    status: TaskStatus = TaskStatus.TODO
    assigned_to: list[int] = []

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    project_id: int | None = None
    status: TaskStatus | None = None
    assigned_to: list[int] | None = None