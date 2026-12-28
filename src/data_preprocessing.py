import pandas as pd
df = pd.read_csv("dataset/crop_data.csv")
print("Original Dataset:")
print(df)
print("\nMissing Values:")
print(df.isnull().sum())
numeric_columns = df.select_dtypes(include="number").columns

df[numeric_columns] = df[numeric_columns].fillna(
    df[numeric_columns].mean()
)
df = df.dropna(subset=["Crop"])
print("\nAfter Data Cleaning:")
print(df.isnull().sum())
df.to_csv("dataset/cleaned_crop_data.csv", index=False)
print("\nCleaned Dataset Saved Successfully!")
