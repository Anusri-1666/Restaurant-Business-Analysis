import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

CSV_PATH = BASE_DIR / "dataset" / "cleaned_restaurants.csv"
DB_PATH = BASE_DIR / "database" / "restaurant.db"

print("Loading cleaned dataset...")

df = pd.read_csv(CSV_PATH)

connection = sqlite3.connect(DB_PATH)

df.to_sql(
    "restaurants",
    connection,
    if_exists="replace",
    index=False
)

sentiment_data = pd.DataFrame({
    "sentiment": ["Positive", "Negative", "Neutral"],
    "total_reviews": [832219, 248052, 237322],
    "percentage": [63.16, 18.83, 18.01]
})

sentiment_data.to_sql(
    "sentiment_summary",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("Database created successfully!")
print("Restaurant records:", len(df))
print("Both database tables saved!")