import pandas as pd
from datetime import datetime
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
def prepare_data():
    df = pd.read_csv("data/car data.csv")
    current_year = datetime.now().year
    df["Car_Age"] = current_year - df["Year"]
    df.drop(columns=["Car_Name", "Year"], inplace=True)
    X = df.drop("Selling_Price", axis=1)
    y = df["Selling_Price"]
    categorical_cols = ["Fuel_Type", "Selling_type", "Transmission"]
    numerical_cols = ["Present_Price", "Driven_kms", "Owner", "Car_Age"]
    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
            ("numerical", SimpleImputer(strategy="median"), numerical_cols)
        ]
    )
    return X, y, preprocessor
if __name__ == "__main__":
    X, y, preprocessor = prepare_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))
    print("Features:", X.columns.tolist())
    print("Preprocessing pipeline created successfully!")
