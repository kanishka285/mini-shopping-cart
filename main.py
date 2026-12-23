import logging
import sqlite3

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(asctime)s - %(message)s",
)

logger = logging.getLogger("uvicorn.error")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)

def get_db_connection():
    connection = sqlite3.connect("shopping.db")
    connection.row_factory = sqlite3.Row
    return connection


class CartItem(BaseModel):
    book_id: int


class UpdateCartItem(BaseModel):
    quantity: int


@app.get("/")
def home():
    logger.info("Mini Shopping Cart home endpoint accessed")
    return {"message": "Welcome to Mini Shopping Cart"}


@app.get("/books")
def get_books():
    connection = get_db_connection()
    try:
        books_from_database = connection.execute("SELECT * FROM books").fetchall()
        return [dict(book) for book in books_from_database]
    finally:
        connection.close()


@app.get("/cart")
def get_cart():
    connection = get_db_connection()
    try:
        cart_items = connection.execute("""
            SELECT cart.book_id AS id, books.title, books.author, books.price, cart.quantity
            FROM cart
            JOIN books ON cart.book_id = books.id
        """).fetchall()

        if not cart_items:
            return {"message": "Your cart is empty"}

        return [dict(item) for item in cart_items]
    finally:
        connection.close()


@app.post("/cart")
def add_to_cart(item: CartItem):
    connection = get_db_connection()
    try:
        book = connection.execute(
            "SELECT id, title FROM books WHERE id = ?",
            (item.book_id,),
        ).fetchone()

        if book is None:
            raise HTTPException(status_code=404, detail="Book not found")

        cart_item = connection.execute(
            "SELECT quantity FROM cart WHERE book_id = ?",
            (item.book_id,),
        ).fetchone()

        if cart_item:
            connection.execute(
                "UPDATE cart SET quantity = quantity + 1 WHERE book_id = ?",
                (item.book_id,),
            )
        else:
            connection.execute(
                "INSERT INTO cart (book_id, quantity) VALUES (?, 1)",
                (item.book_id,),
            )

        connection.commit()
        logger.info(
            "%s (ID: %s) added to cart successfully",
            book["title"],
            item.book_id,
        )
        return {"message": f"Successfully added {book['title']} to the cart"}
    finally:
        connection.close()


@app.put("/cart/{book_id}")
def update_cart_quantity(book_id: int, item: UpdateCartItem):
    connection = get_db_connection()
    try:
        cart_item = connection.execute(
            "SELECT book_id FROM cart WHERE book_id = ?",
            (book_id,),
        ).fetchone()

        if cart_item is None:
            raise HTTPException(status_code=404, detail="Book not found in cart")

        connection.execute(
            "UPDATE cart SET quantity = ? WHERE book_id = ?",
            (item.quantity, book_id),
        )
        connection.commit()
        logger.info(
            "Cart quantity updated for book ID %s to %s",
            book_id,
            item.quantity,
        )
        return {"message": "Cart quantity updated successfully"}
    finally:
        connection.close()


@app.delete("/cart/{book_id}")
def remove_from_cart(book_id: int):
    connection = get_db_connection()
    try:
        cart_item = connection.execute(
            "SELECT book_id FROM cart WHERE book_id = ?",
            (book_id,),
        ).fetchone()

        if cart_item is None:
            raise HTTPException(status_code=404, detail="Book not found in cart")

        connection.execute(
            "DELETE FROM cart WHERE book_id = ?",
            (book_id,),
        )
        connection.commit()
        logger.info("Book ID %s removed from cart successfully", book_id)
        return {"message": "Book removed from cart successfully"}
    finally:
        connection.close()