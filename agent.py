from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama
from tools.api_tool import create_entity, get_entity, update_entity_state, delete_entity, get_entities_list
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")

llm = ChatOllama(base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL)

tools = [create_entity, get_entity, update_entity_state, delete_entity, get_entities_list]

with open("prompts/system.md", "r") as f:
    system_prompt = f.read()

agent = create_react_agent(llm, tools, prompt=system_prompt)
