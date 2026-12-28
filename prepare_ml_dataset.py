
import pandas as pd

file_path = "data/processed/soil-nutrient-analysis.csv"
output_path = "data/processed/village_nutrient_deficiency.csv"

print("Loading Maharashtra micronutrient records...")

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

df = pd.read_csv(
    file_path,
    usecols=columns,
    low_memory=False
)

# Select Maharashtra micronutrient records
df = df[
    (df["state_name"].str.upper() == "MAHARASHTRA") &
    (df["nutrient_type"] == "Micro")
].copy()

# Aggregate sample counts by village, year and nutrient
group_columns = [
    "year",
    "district_name",
    "block_name",
    "village_name",
    "nutrient_name"
]

aggregated = df.pivot_table(
    index=group_columns,
    columns="nutrient_level",
    values="value",
    aggfunc="sum",
    fill_value=0
).reset_index()

# Ensure both category columns exist
for column in ["Deficient", "Sufficient"]:
    if column not in aggregated.columns:
        aggregated[column] = 0

aggregated = aggregated.rename(columns={
    "Deficient": "deficient_samples",
    "Sufficient": "sufficient_samples"
})

aggregated["total_samples"] = (
    aggregated["deficient_samples"] +
    aggregated["sufficient_samples"]
)

# Remove groups without sample counts
aggregated = aggregated[
    aggregated["total_samples"] > 0
].copy()

aggregated["deficiency_percentage"] = (
    aggregated["deficient_samples"] /
    aggregated["total_samples"]
) * 100

aggregated.to_csv(output_path, index=False)

print("\nAGGREGATED DATASET CREATED")

print("\nDataset shape:")
print(aggregated.shape)

print("\nColumns:")
print(aggregated.columns.tolist())

print("\nDeficiency percentage statistics:")
print(aggregated["deficiency_percentage"].describe())

print("\nSample records:")
print(aggregated.head(10).to_string(index=False))

print("\nMissing values:")
print(aggregated.isnull().sum())

print("\nSaved to:", output_path)
print("\nML DATA PREPARATION COMPLETED")
