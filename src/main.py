import logging
from functools import lru_cache
from typing import List, Annotated
from uuid import UUID

from fastapi import FastAPI, HTTPException, Depends
from src.models.tasks import Task, get_task_service
from src import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Personal Task Tracker API",
    description="API для керування особистими завданнями. Лабораторна робота №3.",
    version="1.0.0"
)

task_service = get_task_service()

@lru_cache
def get_settings():
    return config.Settings()

@app.on_event("startup")
def startup_event():
    settings = get_settings()
    if settings.TEST_MODE:
        logger.info("Сервер запущено в тестовому режимі...")
        task1 = Task(title="Тестова задача 1", description="Опис для першої задачі")
        task2 = Task(title="Тестова задача 2", description="Опис для другої задачі")
        task_service.create_task(task1)
        task_service.create_task(task2)

@app.get("/api/tasks", response_model=List[Task])
def get_tasks():
    return task_service.get_tasks()

@app.get("/api/tasks/{task_id}", response_model=Task)
def get_task(task_id: UUID):
    task = task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/api/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    return task_service.create_task(task)

@app.put("/api/tasks/{task_id}", response_model=Task)
def update_task(task_id: UUID, task_update: Task):
    updated_task = task_service.update_task(task_id, task_update)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(task_id: UUID):
    success = task_service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return None