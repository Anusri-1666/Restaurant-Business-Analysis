import sqlite3
from pathlib import Path

db_path = Path("database/restaurant.db")

print("Database exists:", db_path.exists())
print("Database size:", db_path.stat().st_size, "bytes")

connection = sqlite3.connect(db_path)

tables = connection.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table'
""").fetchall()

print("Tables found:", tables)

connection.close()