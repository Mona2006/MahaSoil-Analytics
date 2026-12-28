import pandas as pd
from pathlib import Path

files = [
    "data/raw/soil_samples.csv",
    "data/raw/soil_moisture.csv",
    "data/raw/sm_Maharashtra_2020.csv",
    "data/raw/locations.csv"
]

for file in files:

    path = Path(file)

    print("\n" + "=" * 60)
    print("FILE:", file)
    print("=" * 60)

    if not path.exists():
        print("File not found")
        continue

    try:
        df = pd.read_csv(path, nrows=5, low_memory=False)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nFirst 5 records:")
        print(df.to_string(index=False))

    except Exception as e:
        print("Error:", e)

print("\nRAW DATA INSPECTION COMPLETED")