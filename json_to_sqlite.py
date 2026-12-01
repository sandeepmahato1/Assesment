import sqlite3
import requests

# 1. Fetch data from external REST API
url = "https://openlibrary.org/search.json?q=cybersecurity&limit=5"
response = requests.get(url, timeout=10)
response.raise_for_status()
books_data = response.json().get("docs", [])

# 2. Store in local SQLite database
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    publication_year INTEGER
)
""")

for book in books_data:
    title = book.get("title", "Unknown Title")
    authors = ", ".join(book.get("author_name", ["Unknown Author"]))
    pub_year = book.get("first_publish_year")
    cursor.execute(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        (title, authors, pub_year)
    )

conn.commit()

# 3. Retrieve and display stored data
cursor.execute("SELECT id, title, author, publication_year FROM books")
for row in cursor.fetchall():
    print(row)

conn.close()