import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib

def load_and_preprocess_data(filepath="housing.csv"):
    df = pd.read_csv(filepath)
    
    # Feature Engineering
    # We create per-household metrics to make them compatible with individual 
    # house predictions requested via the UI
    df["rooms_per_household"] = df["total_rooms"] / df["households"]
    df["bedrooms_per_household"] = df["total_bedrooms"] / df["households"]
    
    # Selecting the features we actually want to train on
    features = [
        "housing_median_age", 
        "median_income", 
        "rooms_per_household", 
        "bedrooms_per_household", 
        "ocean_proximity"
    ]
    target = "median_house_value"
    
    X = df[features]
    y = df[target]
    
    return train_test_split(X, y, test_size=0.2, random_state=42)

def build_pipeline():
    numeric_features = ["housing_median_age", "median_income", "rooms_per_household", "bedrooms_per_household"]
    numeric_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    categorical_features = ["ocean_proximity"]
    categorical_transformer = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, numeric_features),
            ("cat", categorical_transformer, categorical_features)
        ])

    # We use a Random Forest which usually performs quite well
    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
    ])
    
    return pipeline

def main():
    print("Loading and preprocessing data...")
    X_train, X_test, y_train, y_test = load_and_preprocess_data()
    
    print("Building and training pipeline...")
    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)
    
    print("Evaluating model...")
    y_pred = pipeline.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Metrics -> RMSE: {rmse:.2f}, MAE: {mae:.2f}, R2: {r2:.4f}")
    
    print("Saving model pipeline...")
    joblib.dump(pipeline, "model.pkl")
    print("Saved to model.pkl")

if __name__ == "__main__":
    main()
