import pandas as pd

file_path = "data/processed/soil-nutrient-analysis.csv"

columns = [
    "year",
    "state_name",
    "district_name",
    "block_name",
    "village_name",
    "nutrient_type",
    "nutrient_name",
    "nutrient_level",
    "value"
]

print("Loading required dataset columns...")

df = pd.read_csv(
    file_path,
    usecols=columns,
    low_memory=False
)

# Select Maharashtra Micro nutrient records
df = df[
    (df["state_name"].str.upper() == "MAHARASHTRA") &
    (df["nutrient_type"] == "Micro")
].copy()

print("\n1. Dataset shape:")
print(df.shape)

print("\n2. Nutrient names:")
print(df["nutrient_name"].value_counts())

print("\n3. Classification by year:")
print(pd.crosstab(df["year"], df["nutrient_level"]))

print("\n4. Classification by nutrient:")
print(pd.crosstab(df["nutrient_name"], df["nutrient_level"]))

print("\n5. Geographical feature counts:")
for column in ["district_name", "block_name", "village_name"]:
    print(column, ":", df[column].nunique())

print("\n6. Missing values:")
print(df.isnull().sum())

print("\n7. Nutrient value statistics:")
print(df.groupby("nutrient_name")["value"].describe())

print("\n8. Sample records:")
print(df.head(10).to_string(index=False))

print("\nML DATA INSPECTION COMPLETED")