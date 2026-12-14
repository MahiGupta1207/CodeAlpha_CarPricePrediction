import pandas as pd
from datetime import datetime
df = pd.read_csv("data/car data.csv")
current_year = datetime.now().year
df["Car_Age"] = current_year - df["Year"]
print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nFirst 5 Rows:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nData Types:")
print(df.dtypes)
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nYear Range:")
print(df["Year"].min(), "-", df["Year"].max())
print("\nSelling Price Statistics:")
print(df["Selling_Price"].describe())
print("\nPresent Price Statistics:")
print(df["Present_Price"].describe())
print("\nCategorical Values:")
for col in ["Fuel_Type", "Selling_type", "Transmission", "Owner"]:
    print(f"{col}: {df[col].unique()}")
print("\nCar Age:")
print(df[["Year", "Car_Age"]].head())