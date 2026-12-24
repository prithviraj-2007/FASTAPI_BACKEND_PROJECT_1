from pydantic import BaseModel,ValidationError

class Product(BaseModel):

    id : int
    food_name : str
    price : int
    quantity : int

products = [
            Product(id=1, food_name="IDLI", price=15, quantity=100),
            Product(id=2, food_name="MASALA DOSA", price=60, quantity=50),
            Product(id=3, food_name="PONGAL", price=40, quantity=40),
            Product(id=4, food_name="MEDU VADA", price=15, quantity=100),
            Product(id=5, food_name="LEMON RICE", price=50, quantity=30),
            Product(id=6, food_name="CURD RICE", price=45, quantity=30),
            Product(id=7, food_name="SOUTH INDIAN MEALS", price=100, quantity=25),
            Product(id=8, food_name="CHICKEN BIRYANI", price=150, quantity=20),
            Product(id=9, food_name="PANEER BUTTERMASALA", price=180, quantity=15),
            Product(id=10, food_name="BUTTER NAAN", price=40, quantity=50),
            Product(id=11, food_name="CHAPATI", price=20, quantity=50),
            Product(id=12, food_name="ALOO PARATHA", price=60, quantity=30),
            Product(id=13, food_name="CHOLA BHATURA", price=90, quantity=20),
            Product(id=14, food_name="VEG FRIEDRICE", price=100, quantity=25),
            Product(id=15, food_name="GULABJAMUN", price=25, quantity=50)
        ]
