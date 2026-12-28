import pandas as pd

file_path = "data/processed/soil-nutrient-analysis.csv"

print("Loading nutrient dataset...")

df = pd.read_csv(file_path, low_memory=False)

print("\nDataset shape:")
print(df.shape)

print("\nNutrient level categories:")
print(df["nutrient_level"].value_counts(dropna=False))

print("\nNutrient names:")
print(df["nutrient_name"].value_counts())

print("\nNutrient types:")
print(df["nutrient_type"].value_counts())

print("\nYears:")
print(df["year"].value_counts())

print("\nStates:")
print(df["state_name"].nunique())
print(df["state_name"].value_counts().head(10))

print("\nMaharashtra records:")
maharashtra = df[
    df["state_name"].str.upper() == "MAHARASHTRA"
]

print("Rows:", len(maharashtra))

print("\nMaharashtra nutrient levels:")
print(maharashtra["nutrient_level"].value_counts())

print("\nInspection completed.")
print("\nNUTRIENT-WISE LEVEL DISTRIBUTION")

print(pd.crosstab(
    maharashtra["nutrient_name"],
    maharashtra["nutrient_level"]
))

print("\nNUTRIENT TYPE-WISE LEVEL DISTRIBUTION")

print(pd.crosstab(
    maharashtra["nutrient_type"],
    maharashtra["nutrient_level"]
))

print("\nUNIQUE NUTRIENT NAMES")
print(maharashtra["nutrient_name"].unique())

print("\nUNIQUE NUTRIENT TYPES")
print(maharashtra["nutrient_type"].unique())