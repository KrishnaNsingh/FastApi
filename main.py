from fastapi import FastAPI, HttpException

app = FastAPI()

item = []


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/item")
def create_item(name: str):
    item.append(name)
    return {"message": f"Item '{name}' created successfully."}


@app.get("/item/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id, "name": item[item_id] if item_id < len(item) 
            else HttpException(status_code=404, detail="Item not found")}