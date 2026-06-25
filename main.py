from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

item = []


class Item(BaseModel):
    text: str = None
    is_done: bool = False

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/item")
def create_item(name: Item):
    item.append(name)
    return {"message": f"Item '{name}' created successfully."}

@app.get("/item")
def list_items(limit: int = 10):
    return item[0:limit]


@app.get("/item/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id, "name": item[item_id] if item_id < len(item) 
            else HTTPException(status_code=404, detail="Item not found")}