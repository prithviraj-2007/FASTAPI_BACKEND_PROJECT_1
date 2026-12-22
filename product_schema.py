from pydantic import BaseModel

class Product(BaseModel):
    id : int
    food_name : str
    price : int
    quantity : int

