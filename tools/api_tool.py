import requests
from langchain.tools import tool
import os
from dotenv import load_dotenv

load_dotenv()

MOCK_API_BASE_URL = os.getenv("MOCK_API_BASE_URL", "http://localhost:8000")

@tool
def create_entity(name: str, state: str = "active") -> str:
    """Создать новую сущность с именем и состоянием."""
    url = f"{MOCK_API_BASE_URL}/entities"
    payload = {"name": name, "state": state}
    response = requests.post(url, json=payload)
    print(f"API call: POST {url} with {payload}, status: {response.status_code}")  # Debug output
    if response.status_code == 200:
        return str(response.json())
    else:
        return f"Error: {response.text}"

@tool
def get_entity(entity_id: int) -> str:
    """Получить сущность по ID."""
    url = f"{MOCK_API_BASE_URL}/entities/{entity_id}"
    response = requests.get(url)
    print(f"API call: GET {url}, status: {response.status_code}")  # Debug output
    if response.status_code == 200:
        return str(response.json())
    else:
        return f"Error: {response.text}"

@tool
def update_entity_state(entity_id: int, state: str) -> str:
    """Обновить состояние сущности по ID."""
    url = f"{MOCK_API_BASE_URL}/entities/{entity_id}"
    payload = {"state": state}
    response = requests.put(url, json=payload)
    print(f"API call: PUT {url} with {payload}, status: {response.status_code}")  # Debug output
    if response.status_code == 200:
        return str(response.json())
    else:
        return f"Error: {response.text}"

@tool
def delete_entity(entity_id: int) -> str:
    """Удалить сущность по ID."""
    url = f"{MOCK_API_BASE_URL}/entities/{entity_id}"
    response = requests.delete(url)
    print(f"API call: DELETE {url}, status: {response.status_code}")  # Debug output
    if response.status_code == 200:
        return str(response.json())
    else:
        return f"Error: {response.text}"

@tool
def get_entities_list() -> str:
    """Получить список всех сущностей."""
    url = f"{MOCK_API_BASE_URL}/entities"
    response = requests.get(url)
    print(f"API call: GET {url}, status: {response.status_code}")  # Debug output
    if response.status_code == 200:
        return str(response.json())
    else:
        return f"Error: {response.text}"
