from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)

books = [
    {"id": 1, "title": "Java Basics", "author": "James Gosling", "price": 450},
    {"id": 2, "title": "Python Programming", "author": "Mark Lutz", "price": 500},
    {"id": 3, "title": "Clean Code", "author": "Robert C. Martin", "price": 650},
    {"id": 4, "title": "HTML and CSS Guide", "author": "Jon Duckett", "price": 350},
    {"id": 5, "title": "JavaScript Basics", "author": "David Flanagan", "price": 400},
    {"id": 6, "title": "Spring Boot Guide", "author": "Craig Walls", "price": 550},
    {"id": 7, "title": "Database Management", "author": "Abraham Silberschatz", "price": 600},
    {"id": 8, "title": "Web Development", "author": "Chris Coyier", "price": 480},
    {"id": 9, "title": "Data Structures", "author": "Mark Allen Weiss", "price": 520},
    {"id": 10, "title": "Computer Networks", "author": "Andrew S. Tanenbaum", "price": 700},
]

cart = []


class CartItem(BaseModel):
    book_id: int


class UpdateCartItem(BaseModel):
    quantity: int


@app.get("/")
def home():
    return {"message": "Welcome to Mini Shopping Cart"}


@app.get("/books")
def get_books():
    return books


@app.get("/cart")
def get_cart():
    if not cart:
        return {"message": "Your cart is empty"}

    return cart


@app.post("/cart")
def add_to_cart(item: CartItem):
    for book in books:
        if book["id"] == item.book_id:
            for cart_book in cart:
                if cart_book["id"] == book["id"]:
                    cart_book["quantity"] += 1
                    return {"message": f"Successfully added {book['title']} to the cart"}

            cart_book = book.copy()
            cart_book["quantity"] = 1
            cart.append(cart_book)
            return {"message": f"Successfully added {book['title']} to the cart"}

    raise HTTPException(status_code=404, detail="Book not found")


@app.put("/cart/{book_id}")
def update_cart_quantity(book_id: int, item: UpdateCartItem):
    for cart_book in cart:
        if cart_book["id"] == book_id:
            cart_book["quantity"] = item.quantity
            return {"message": "Cart quantity updated successfully"}

    raise HTTPException(status_code=404, detail="Book not found in cart")


@app.delete("/cart/{book_id}")
def remove_from_cart(book_id: int):
    for cart_book in cart:
        if cart_book["id"] == book_id:
            cart.remove(cart_book)
            return {"message": "Book removed from cart successfully"}

    raise HTTPException(status_code=404, detail="Book not found in cart")