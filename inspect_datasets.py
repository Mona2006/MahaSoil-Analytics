
import pandas as pd
from pathlib import Path

# Project data directory
DATA_DIR = Path("data")

# Find all CSV files inside data folder
csv_files = list(DATA_DIR.rglob("*.csv"))

print("=" * 70)
print("MAHASOIL ANALYTICS - DATASET INSPECTION")
print("=" * 70)

for file in csv_files:

    print("\n" + "=" * 70)
    print("FILE:", file)
    print("=" * 70)

    try:
        df = pd.read_csv(file, low_memory=False)

        print("\nDataset Shape:")
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        print("\nFirst 3 Records:")
        print(df.head(3).to_string(index=False))

    except Exception as e:
        print("ERROR:", e)

print("\n" + "=" * 70)
print("DATASET INSPECTION COMPLETED")
print("=" * 70)
