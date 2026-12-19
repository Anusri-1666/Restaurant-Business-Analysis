
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
DATA_FILE = BASE_DIR / "dataset" / "cleaned_restaurants.csv"

df = pd.read_csv(DATA_FILE)

print("RESTAURANT BUSINESS ANALYSIS")
print("=" * 40)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Total restaurants:", len(df))
print("Total columns:", len(df.columns))

# 2. Rating analysis
print("\n2. RESTAURANT RATING ANALYSIS")
print("Average rating:", round(df["rate"].mean(), 2))
print("Highest rating:", df["rate"].max())
print("Lowest rating:", df["rate"].min())

# 3. Cost analysis
cost_column = "approx_cost(for two people)"

print("\n3. COST ANALYSIS")
print("Average cost for two:", round(df[cost_column].mean(), 2))
print("Median cost for two:", df[cost_column].median())

# 4. Online ordering analysis
print("\n4. ONLINE ORDER ANALYSIS")
print(df["online_order"].value_counts())

# 5. Top restaurant locations
print("\n5. TOP 10 RESTAURANT LOCATIONS")
print(df["location"].value_counts().head(10))

# 6. Top cuisines
print("\n6. TOP 10 CUISINES")

cuisines = df["cuisines"].dropna().str.split(",").explode().str.strip()
print(cuisines.value_counts().head(10))

# 7. Missing values
print("\n7. MISSING VALUE ANALYSIS")
print(df.isnull().sum())

print("\nAnalysis completed successfully!")
