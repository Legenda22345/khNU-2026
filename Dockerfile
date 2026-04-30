# Используем официальный легкий образ Python
FROM python:3.11-slim

# Передача аргумента версии приложения
ARG APP_VERSION=1.0.0
ENV APPLICATION_VERSION=$APP_VERSION

# Устанавливаем рабочую папку внутри контейнера
WORKDIR /app

# Копируем файл с зависимостями
COPY requirements.txt .

# Устанавливаем библиотеки
RUN pip install --no-cache-dir -r requirements.txt

# Копируем папку с кодом src
COPY src/ ./src/

# Открываем порт 8000
EXPOSE 8000

# Команда для запуска сервера FastAPI
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]