import pandas as pd

file_path = "data/processed/soil-nutrient-analysis.csv"

columns = [
    "year",
    "state_name",
    "district_name",
    "block_name",
    "village_name",
    "nutrient_name",
    "nutrient_level",
    "value"
]

print("Loading Maharashtra Micro nutrient data...")

df = pd.read_csv(
    file_path,
    usecols=columns,
    low_memory=False
)

df = df[
    (df["state_name"].str.upper() == "MAHARASHTRA") &
    (df["nutrient_name"].isin([
        "Boron", "Copper", "Iron",
        "Manganese", "Sulphur", "Zinc"
    ]))
].copy()

# Check value distribution by classification
print("\n1. Value statistics by nutrient level:")

print(
    df.groupby("nutrient_level")["value"]
    .describe()
)

# Check records for each village and nutrient
group_columns = [
    "year",
    "district_name",
    "block_name",
    "village_name",
    "nutrient_name"
]

grouped = df.groupby(group_columns).agg(
    Record_Count=("nutrient_level", "count"),
    Unique_Levels=("nutrient_level", "nunique"),
    Total_Value=("value", "sum")
).reset_index()

print("\n2. Records per village-nutrient group:")
print(grouped["Record_Count"].value_counts())

print("\n3. Unique classification levels per group:")
print(grouped["Unique_Levels"].value_counts())

print("\n4. Total value statistics per group:")
print(grouped["Total_Value"].describe())

print("\n5. Sample grouped records:")
print(grouped.head(15).to_string(index=False))

print("\n6. Duplicate records:")
print(df.duplicated().sum())

print("\nNUTRIENT STRUCTURE CHECK COMPLETED")