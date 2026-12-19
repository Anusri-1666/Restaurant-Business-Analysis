
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "restaurant.db"
SQL_PATH = BASE_DIR / "database" / "queries.sql"

connection = sqlite3.connect(DB_PATH)

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_content = file.read()

queries = sql_content.split(";")

for i, query in enumerate(queries, start=1):
    if query.strip():
        print("\nQUERY", i)
        print("=" * 40)

        cursor = connection.execute(query)
        results = cursor.fetchall()

        for row in results:
            print(row)

        print("Rows returned:", len(results))

connection.close()

print("\nAll SQL queries executed successfully!")
