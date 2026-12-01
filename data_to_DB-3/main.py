import csv
import sqlite3

DB_NAME = "users.db"
FILE_NAME = "users.csv" # sample csv with data


def move_csv_to_db():
    conn = sqlite3.connect(DB_NAME)
    cr = conn.cursor()

    cr.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    with open(FILE_NAME, "r", encoding="utf-8") as f:
        r = csv.DictReader(f)
        users = []
        for row in r:
            name = row["name"].strip()
            email = row["email"].strip()
            users.append((name, email))

    cr.executemany("INSERT INTO users (name, email) VALUES (?, ?)", users)

    conn.commit()

    cr.execute("SELECT * from users")
    for row in cr.fetchall():
        print(row)

    conn.close()


if __name__ == "__main__":
    move_csv_to_db()
