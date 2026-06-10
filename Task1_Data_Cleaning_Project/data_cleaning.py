import pandas as pd

# Load dataset
df = pd.read_csv("raw_data.csv")

print("Original Shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
for col in df.select_dtypes(include=["int64", "float64"]).columns:
    df[col] = df[col].fillna(df[col].mean())

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Standardize text columns
for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].str.strip().str.title()

# Validate structure
print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nData Cleaning Completed Successfully!")
