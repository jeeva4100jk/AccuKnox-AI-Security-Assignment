import requests
import sqlite3

# Step 1: Fetch data from API
url = "https://openlibrary.org/search.json?q=python&limit=5"

response = requests.get(url)
print(response.status_code)
print(response.json())

data = response.json()
books = data["docs"]
print(books[0])

# Insert books into database
for book in books:
    title = book.get("title")
    authors = book.get("author_name") or ["Unknown"]
    author = authors[0]
    year = book.get("first_publish_year")
    
# Connect to SQLite database
connection = sqlite3.connect("books.db")

# Create cursor
cursor = connection.cursor()

# Create books table
cursor.execute("""CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT UNIQUE, author TEXT, year INTEGER)""")

# Insert books into database
for book in books:
    title = book.get("title")
    authors = book.get("author_name") or ["Unknown"]
    author = authors[0]
    year = book.get("first_publish_year")

    cursor.execute("""INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)""", (title, author, year))

connection.commit()
print("All books inserted successfully!")

# Retrieve books
cursor.execute("SELECT * FROM books")
stored_books = cursor.fetchall()

for book in stored_books:
    print(book)

connection.close()