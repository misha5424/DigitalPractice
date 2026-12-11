from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Items API")


class ItemCreate(BaseModel):
    name: str
    description: str | None = None


items_db: list[dict[str, str | None]] = []


@app.get("/hello")
def say_hello() -> dict[str, str]:
    return   {"message": "Hello, world!"}


@app.get("/item/{name}")
def get_item(name: str) -> dict[str, str | None]:
    for item in items_db:
        if item["name"] == name:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@app.post("/item", status_code=201)
def create_item(item: ItemCreate) -> dict[str, str | None]:
    new_item = {"name": item.name, "description": item.description}
    items_db.append(new_item)
    return new_item


@app.get("/items")
def list_items() -> dict[str, list[dict[str, str | None]]]:
    return {"items": items_db}
