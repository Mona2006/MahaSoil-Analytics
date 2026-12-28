
import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import (
    GroupShuffleSplit,
    GroupKFold,
    RandomizedSearchCV
)

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("Loading ML dataset...")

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

# Recreate the original train/test split
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=groups)
)

X_train = X.iloc[train_idx]
X_test = X.iloc[test_idx]

y_train = y.iloc[train_idx]
y_test = y.iloc[test_idx]

groups_train = groups.iloc[train_idx]

# Preprocessing
preprocessor = ColumnTransformer([
    (
        "categorical",
        Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]),
        features
    )
])

pipeline = Pipeline([
    ("preprocessing", preprocessor),
    (
        "model",
        RandomForestRegressor(
            random_state=42,
            n_jobs=-1
        )
    )
])

# Hyperparameter search
parameters = {
    "model__n_estimators": [80, 120],
    "model__max_depth": [15, 20],
    "model__min_samples_leaf": [5, 10],
    "model__max_features": [0.8, 1.0]
}

search = RandomizedSearchCV(
    estimator=pipeline,
    param_distributions=parameters,
    n_iter=6,
    scoring="neg_mean_absolute_error",
    cv=GroupKFold(n_splits=3),
    random_state=42,
    n_jobs=1,
    verbose=2
)

print("\nStarting Random Forest optimization...")

search.fit(
    X_train,
    y_train,
    groups=groups_train
)

print("\nBEST PARAMETERS:")
print(search.best_params_)

print("\nBest cross-validation MAE:")
print(-search.best_score_)

# Evaluate tuned model on untouched test data
best_model = search.best_estimator_

predictions = best_model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("\nOPTIMIZED MODEL PERFORMANCE")
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))
print("R2 Score:", round(r2, 4))

# Compare with original model
original_model = joblib.load(
    "models/best_soil_deficiency_model.joblib"
)

old_predictions = original_model.predict(X_test)

old_mae = mean_absolute_error(y_test, old_predictions)

print("\nORIGINAL RANDOM FOREST MAE:", round(old_mae, 4))

os.makedirs("reports", exist_ok=True)

search_results = pd.DataFrame(search.cv_results_)

search_results.to_csv(
    "reports/random_forest_optimization.csv",
    index=False
)

# Replace model only if tuned model improves test MAE
if mae < old_mae:
    joblib.dump(
        best_model,
        "models/best_soil_deficiency_model.joblib"
    )
    print("\nImproved model saved successfully.")
else:
    print("\nOriginal model retained because tuned model did not improve.")

print("\nOPTIMIZATION COMPLETED")
