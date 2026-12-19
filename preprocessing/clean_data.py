
import pandas as pd
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
INPUT_FILE = BASE_DIR / "dataset" / "cleaned_restaurants.csv"
OUTPUT_FILE = BASE_DIR / "dataset" / "cleaned_restaurants.csv"

# Load cleaned dataset
df = pd.read_csv(INPUT_FILE)

print("Dataset loaded successfully!")
print("Original shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Standardize text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Save verified dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nPreprocessing verification completed!")
print("Final dataset shape:", df.shape)
print("Saved file:", OUTPUT_FILE)
