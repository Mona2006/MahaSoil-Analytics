
import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import GroupShuffleSplit
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# --------------------------------------------------
# 1. Load prepared dataset
# --------------------------------------------------

file_path = "data/processed/village_nutrient_deficiency.csv"

print("Loading prepared ML dataset...")

df = pd.read_csv(file_path)

print("Dataset shape:", df.shape)

# --------------------------------------------------
# 2. Select features and target
# --------------------------------------------------

feature_columns = [
    "year",
    "district_name",
    "block_name",
    "nutrient_name"
]

target_column = "deficiency_percentage"

X = df[feature_columns].copy()
y = df[target_column].copy()

# Keep all records belonging to a village together
groups = (
    df["district_name"].astype(str) + "|" +
    df["block_name"].astype(str) + "|" +
    df["village_name"].astype(str)
)

# --------------------------------------------------
# 3. Split training and testing data
# --------------------------------------------------

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_index, test_index = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_index]
X_test = X.iloc[test_index]

y_train = y.iloc[train_index]
y_test = y.iloc[test_index]

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

print(
    "Training villages:",
    groups.iloc[train_index].nunique()
)

print(
    "Testing villages:",
    groups.iloc[test_index].nunique()
)

# --------------------------------------------------
# 4. Preprocessing
# --------------------------------------------------

categorical_features = feature_columns

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            Pipeline([
                (
                    "imputer",
                    SimpleImputer(strategy="most_frequent")
                ),
                (
                    "encoder",
                    OneHotEncoder(handle_unknown="ignore")
                )
            ]),
            categorical_features
        )
    ]
)

# --------------------------------------------------
# 5. Define ML algorithms
# --------------------------------------------------

models = {
    "Baseline": DummyRegressor(strategy="mean"),

    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        max_depth=18,
        min_samples_leaf=10,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=80,
        max_depth=20,
        min_samples_leaf=5,
        max_features=0.8,
        n_jobs=-1,
        random_state=42
    )
}

# --------------------------------------------------
# 6. Train and evaluate models
# --------------------------------------------------

results = []
trained_models = {}

for name, model in models.items():

    print("\nTraining:", name)

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = np.sqrt(
        mean_squared_error(y_test, predictions)
    )

    r2 = r2_score(
        y_test,
        predictions
    )

    results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2 Score": r2
    })

    trained_models[name] = pipeline

    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("R2 Score:", round(r2, 4))

# --------------------------------------------------
# 7. Compare model performance
# --------------------------------------------------

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="MAE",
    ascending=True
)

print("\nMODEL COMPARISON")
print(results_df.to_string(index=False))

# --------------------------------------------------
# 8. Save comparison results
# --------------------------------------------------

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

results_df.to_csv(
    "reports/ml_model_comparison.csv",
    index=False
)

# --------------------------------------------------
# 9. Save best model
# --------------------------------------------------

best_model_name = results_df.iloc[0]["Model"]

best_model = trained_models[best_model_name]

if best_model_name != "Baseline":
    joblib.dump(
        best_model,
        "models/best_soil_deficiency_model.joblib"
    )

    print("\nBest model saved successfully.")

else:
    print(
        "\nWARNING: Baseline performed best. "
        "Do not deploy a complex model yet."
    )

print("\nBest model:", best_model_name)

print("\nML TRAINING AND EVALUATION COMPLETED")
