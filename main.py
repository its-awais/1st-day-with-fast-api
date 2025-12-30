from enum import Enum
from fastapi import FastAPI
from pydantic import BaseModel



class Item(BaseModel):
    id: int
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

app = FastAPI();


@app.post("/items/")
async def create_item(item: Item):
    item_dict = item.model_dump()# model_dump() used to convert the pyndantic base model back to dictionary
    if item.tax  is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price with tax": price_with_tax})
    return item_dict

@app.put("/items/{items_id}")
async def update_item(items_id : int, item: Item):
      item_dict = item.model_dump()
      if items_id != item.id:
           return {"message": "id does not exist"}
      else:   
           item_dict.update({"name": "mudasir"})
      return item_dict
           