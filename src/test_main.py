from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_info():
    """Тестуємо отримання інформації про додаток"""
    response = client.get("/api/info")
    assert response.status_code == 200

def test_create_task():
    """Тестуємо створення нової задачі"""
    new_task = {"title": "Тест", "description": "Тестовий опис"}
    response = client.post("/api/tasks", json=new_task)
    assert response.status_code == 201

def test_get_tasks():
    """Тестуємо отримання списку задач"""
    response = client.get("/api/tasks")
    assert response.status_code == 200