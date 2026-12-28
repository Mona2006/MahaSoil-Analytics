
import os
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("Loading dataset and trained model...")

df = pd.read_csv(
    "data/processed/village_nutrient_deficiency.csv"
)

features = [
    "year",
    "district_name",
    "block_name",
    "nutrient_name"
]

X = df[features]
y = df["deficiency_percentage"]

groups = (
    df["district_name"].astype(str) + "|" +
    df["block_name"].astype(str) + "|" +
    df["village_name"].astype(str)
)

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_test = X.iloc[test_idx]
y_test = y.iloc[test_idx]

model = joblib.load(
    "models/best_soil_deficiency_model.joblib"
)

predictions = model.predict(X_test)

os.makedirs("reports/charts", exist_ok=True)

# 1. Actual vs Predicted
plt.figure(figsize=(8, 6))

plt.scatter(
    y_test,
    predictions,
    alpha=0.25
)

plt.plot(
    [0, 100],
    [0, 100],
    linestyle="--"
)

plt.xlabel("Actual Deficiency Percentage")
plt.ylabel("Predicted Deficiency Percentage")
plt.title("Actual vs Predicted Soil Nutrient Deficiency")
plt.xlim(0, 100)
plt.ylim(0, 100)
plt.tight_layout()

plt.savefig(
    "reports/charts/actual_vs_predicted.png",
    dpi=300
)

plt.close()

# 2. Residual Distribution
residuals = y_test - predictions

plt.figure(figsize=(8, 6))

plt.hist(
    residuals,
    bins=40,
    edgecolor="black"
)

plt.xlabel("Prediction Error (Actual - Predicted)")
plt.ylabel("Frequency")
plt.title("Residual Distribution")

plt.tight_layout()

plt.savefig(
    "reports/charts/residual_distribution.png",
    dpi=300
)

plt.close()

# 3. Model Comparison
comparison = pd.read_csv(
    "reports/ml_model_comparison.csv"
)

plt.figure(figsize=(9, 6))

plt.bar(
    comparison["Model"],
    comparison["MAE"]
)

plt.ylabel("Mean Absolute Error")
plt.title("Comparison of Machine Learning Models")
plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    "reports/charts/model_comparison.png",
    dpi=300
)

plt.close()

# 4. Performance Summary
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

summary = pd.DataFrame({
    "Metric": ["MAE", "RMSE", "R2 Score"],
    "Value": [mae, rmse, r2]
})

summary.to_csv(
    "reports/model_evaluation_summary.csv",
    index=False
)

print("\nMODEL EVALUATION")
print(summary.to_string(index=False))

print("\nCharts saved successfully:")
print("1. actual_vs_predicted.png")
print("2. residual_distribution.png")
print("3. model_comparison.png")

print("\nMODEL EVALUATION COMPLETED")
