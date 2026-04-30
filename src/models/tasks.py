from uuid import UUID, uuid4
from pydantic import BaseModel, Field
from typing import List, Optional

# Схема задачи
class Task(BaseModel):
    id: Optional[UUID] = Field(default_factory=uuid4)
    title: str
    description: str

# Сервис, который управляет задачами в памяти
class TaskService:
    def __init__(self):
        self.tasks = []

    def get_tasks(self) -> List[Task]:
        return self.tasks

    def get_task(self, task_id: UUID) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def create_task(self, task: Task) -> Task:
        self.tasks.append(task)
        return task

    def update_task(self, task_id: UUID, task_update: Task) -> Optional[Task]:
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks[i].title = task_update.title
                self.tasks[i].description = task_update.description
                return self.tasks[i]
        return None

    def delete_task(self, task_id: UUID) -> bool:
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i) # Вот тут мы РЕАЛЬНО удаляем задачу
                return True
        return False

# Создаем один общий объект сервиса
_service = TaskService()

def get_task_service():
    return _service