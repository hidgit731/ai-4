# LangGraph Training Agent

## Описание
Этот проект реализует тренировочного агента на LangGraph с использованием create_react_agent. Агент принимает запросы пользователя на естественном языке, интерпретирует намерение, вызывает API-методы через tool и возвращает структурированный результат.

## Настройка
1. Установите uv: `pip install uv`
2. Создайте виртуальное окружение: `uv venv`
3. Активируйте: `source .venv/bin/activate` (Linux/Mac) или `.venv\Scripts\activate` (Windows)
4. Установите зависимости: `uv pip install -r requirements.txt`
5. Настройте .env: скопируйте .env.example в .env и укажите нужные значения.
6. Запустите Ollama: `ollama serve` и убедитесь, что модель llama3.1:8b загружена (`ollama pull llama3.1:8b`).
7. Запустите mock API: `uv run uvicorn api.mock_api:app --reload --host 0.0.0.0 --port 8000`
8. Запустите агента: `uv run python main.py "создай пользователя с именем Alex"`

## LLM
- Провайдер: Ollama
- Модель: llama3.1:8b
- Настройка: Убедитесь, что Ollama запущен на localhost:11434.

## API
Mock API с операциями:
- POST /entities: создать сущность (принимает {"name": str, "state": str})
- GET /entities/{id}: получить сущность по ID
- PUT /entities/{id}: обновить состояние сущности (принимает {"state": str})
- DELETE /entities/{id}: удалить сущность по ID
- GET /entities: получить список сущностей

## Контракт ответа агента
Ответ агента в формате:
