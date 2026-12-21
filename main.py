from fastapi import FastAPI

from product_schema import Product

app = FastAPI()

@app.get("/home")
def home_page():
    return "WELCOME TO  NISARGA RESTAURANT"


products = [
    Product(id=1, food_name="IDLI", price=15, quantity=100),
    Product(id=2, food_name="MASALA DOSA", price=60, quantity=50),
    Product(id=3, food_name="PONGAL", price=40, quantity=40),
    Product(id=4, food_name="MEDU VADA", price=15, quantity=100),
    Product(id=5, food_name="LEMON RICE", price=50, quantity=30),
    Product(id=6, food_name="CURD RICE", price=45, quantity=30),
    Product(id=7, food_name="SOUTH INDIAN MEALS", price=100, quantity=25),
    Product(id=8, food_name="CHICKEN BIRYANI", price=150, quantity=20),
    Product(id=9, food_name="PANEER BUTTER MASALA", price=180, quantity=15),
    Product(id=10, food_name="BUTTER NAAN", price=40, quantity=50),
    Product(id=11, food_name="CHAPATI", price=20, quantity=50),
    Product(id=12, food_name="ALOO PARATHA", price=60, quantity=30),
    Product(id=13, food_name="CHOLA BHATURA", price=90, quantity=20),
    Product(id=14, food_name="VEG FRIED RICE", price=100, quantity=25),
    Product(id=15, food_name="GULAB JAMUN", price=25, quantity=50)
]

@app.get("/products")
def allprod():
    return products

@app.get("/products/{search_inp}")
def prod_by_id(search_inp:int):
    for i in range(len(products)):
        if products[i].id == search_inp:
            return products[i]
    return "FOOD UNAVAILABLE"



@app.post("/add")
def add_product(add_prod:Product):
    products.append(add_prod)
    return add_prod


@app.put("/alter")
def alert_menu(id:int,alter_prod:Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = alter_prod
            return "NEW FOOD ADDED TO MENU"
    return "NO SUCH FOOD ID EXIST"


@app.patch("/reduce qty")
def buy_food(id:int,qty:int):
    for i in range(len(products)):
        if products[i].id == id :

            if qty <= products[i].quantity :
                products[i].quantity -= qty
                return "QUANTITY MODIFIED"
            
            else:
                return "INSUFFICIENT QUANTITY"
            
    return "NO SUCH FOOD ID EXIST"


@app.delete("/delete_prod")
def delete_prod(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i] 
            return "FOOD REMOVED FROM MENU"
    return "NO SUCH FOOD ID EXIST"
