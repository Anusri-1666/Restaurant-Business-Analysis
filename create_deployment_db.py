
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SOURCE_DB = BASE_DIR / "database" / "restaurant.db"
TARGET_DB = BASE_DIR / "database" / "restaurant_deploy.db"

connection = sqlite3.connect(TARGET_DB)

try:
    connection.execute("DROP TABLE IF EXISTS restaurants")
    connection.execute("DROP TABLE IF EXISTS sentiment_summary")

    connection.execute(
        "ATTACH DATABASE ? AS original", (str(SOURCE_DB),)
    )

    connection.execute("""
        CREATE TABLE restaurants AS
        SELECT name, location, cuisines, rate, votes,
               "approx_cost(for two people)", online_order
        FROM original.restaurants
    """)

    # Repair this specific corrupted restaurant name
    connection.execute("""
        UPDATE restaurants
        SET name = 'Café Down The Alley'
        WHERE name LIKE 'Caf%Down The Alley'
    """)

    connection.execute("""
        CREATE TABLE sentiment_summary AS
        SELECT sentiment, total_reviews, percentage
        FROM original.sentiment_summary
    """)

    connection.commit()

    print("Deployment database created!")
    print("Restaurant records:",
          connection.execute("SELECT COUNT(*) FROM restaurants").fetchone()[0])

    print("Repaired names:",
          connection.execute(
              "SELECT name FROM restaurants WHERE name LIKE '%Down The Alley%'"
          ).fetchall())

finally:
    connection.close()
