from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()

entities = {}  # In-memory storage for simplicity
entity_id_counter = 1

class EntityCreate(BaseModel):
    name: str
    state: str = "active"

class EntityUpdate(BaseModel):
    state: str

@app.post("/entities")
def create_entity(entity: EntityCreate):
    global entity_id_counter
    new_entity = {"id": entity_id_counter, "name": entity.name, "state": entity.state}
    entities[entity_id_counter] = new_entity
    entity_id_counter += 1
    return new_entity

@app.get("/entities/{entity_id}")
def get_entity(entity_id: int):
    if entity_id not in entities:
        raise HTTPException(status_code=404, detail="Entity not found")
    return entities[entity_id]

@app.put("/entities/{entity_id}")
def update_entity_state(entity_id: int, update: EntityUpdate):
    if entity_id not in entities:
        raise HTTPException(status_code=404, detail="Entity not found")
    entities[entity_id]["state"] = update.state
    return entities[entity_id]

@app.delete("/entities/{entity_id}")
def delete_entity(entity_id: int):
    if entity_id not in entities:
        raise HTTPException(status_code=404, detail="Entity not found")
    deleted_entity = entities.pop(entity_id)
    return {"message": "Entity deleted", "entity": deleted_entity}

@app.get("/entities")
def get_entities_list():
    return list(entities.values())

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
