import sqlite3

import requests

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"
DB_NAME = "books.db"


def fetch_book_info():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    books = []
    for doc in data.get("docs", []):
        title = doc.get("title", "Unknown Title")
        authors = doc.get("author_name", ["Unknown Author"])
        author = ", ".join(authors)
        pub_year = doc.get("first_publish_year", None)
        books.append((title, author, pub_year))
    return books


def store_show_books(books):
    conn = sqlite3.connect(DB_NAME)
    cr = conn.cursor()

    cr.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            publication_year INTEGER
        )
    """)

    cr.executemany(
        "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
        books,
    )
    conn.commit()

    cr.execute("SELECT * FROM books")
    rows = cr.fetchall()

    print(f"{'ID':<4} | {'Year':<6} | {'Title':<40} | {'Author'}")
    print("-" * 80)
    for r in rows:
        book_id, title, author, year = r
        year_str = str(year) if year else "N/A"
        print(f"{book_id:<4} | {year_str:<6} | {title[:38]:<40} | {author}")

    conn.close()


if __name__ == "__main__":
    books_info = fetch_book_info()
    store_show_books(books_info)
