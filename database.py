import sqlite3

connection = sqlite3.connect("shopping.db")
connection.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        price REAL
    )
""")
print("Books table created successfully!")

book_data = [
    (1, "Java Basics", "James Gosling", 450),
    (2, "Python Programming", "Mark Lutz", 500),
    (3, "Clean Code", "Robert C. Martin", 650),
    (4, "HTML and CSS Guide", "Jon Duckett", 350),
    (5, "JavaScript Basics", "David Flanagan", 400),
    (6, "Spring Boot Guide", "Craig Walls", 550),
    (7, "Database Management", "Abraham Silberschatz", 600),
    (8, "Web Development", "Chris Coyier", 480),
    (9, "Data Structures", "Mark Allen Weiss", 520),
    (10, "Computer Networks", "Andrew S. Tanenbaum", 700),
]

connection.executemany("""
    INSERT OR IGNORE INTO books (id, title, author, price)
    VALUES (?, ?, ?, ?)
""", book_data)
connection.commit()


connection.execute("""
    CREATE TABLE IF NOT EXISTS cart (
        book_id INTEGER PRIMARY KEY,
        quantity INTEGER
    )
""")
print("Cart table created successfully!")

books = connection.execute("SELECT * FROM books")
for book in books:
    print(book)

connection.execute("""
    INSERT OR IGNORE INTO cart (book_id, quantity)
    VALUES (1, 1)
""")
connection.commit()

cart = connection.execute("SELECT * FROM cart")
for item in cart:
    print(item)

connection.close()
