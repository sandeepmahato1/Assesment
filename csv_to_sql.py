import csv
import sqlite3
from pathlib import Path

# Resolve paths relative to the script's folder (D:\Assesment)
base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "users.csv"
db_path = base_dir / "users.db"

# Create a sample users.csv if it does not already exist
if not csv_path.exists():
    sample_users = [
        {"name": "Sandeep Mahato", "email": "sandeep@example.com"},
        {"name": "Ananya Sharma", "email": "ananya@example.com"},
        {"name": "Rohan Verma", "email": "rohan@example.com"},
    ]
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "email"])
        writer.writeheader()
        writer.writerows(sample_users)

# Connect to SQLite and insert CSV data
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

with open(csv_path, mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"].strip(), row["email"].strip())
        )

conn.commit()

# Verifying imported records
cursor.execute("SELECT id, name, email FROM users")
for record in cursor.fetchall():
    print(record)

conn.close()