
import pandas as pd
import numpy as np
from pathlib import Path

# ==================================
# 1. LOAD DATASET
# ==================================

BASE_DIR = Path(__file__).resolve().parent.parent
input_file = BASE_DIR / "dataset" / "raw_accidents.csv"
output_file = BASE_DIR / "dataset" / "cleaned_accidents.csv"

df = pd.read_csv(input_file)

print("Original dataset shape:", df.shape)

# ==================================
# 2. REMOVE DUPLICATES
# ==================================

df = df.drop_duplicates()
df = df.drop_duplicates(subset=["accident_id"])

# ==================================
# 3. CLEAN TEXT COLUMNS
# ==================================

text_columns = df.select_dtypes(
    include=["object", "str"]
).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# ==================================
# 4. HANDLE MISSING VALUES
# ==================================

# Festival is optional information.
df["festival"] = df["festival"].fillna("Not Specified")

# Fill missing categorical values.
categorical_columns = [
    "city", "state", "road_type",
    "weather", "visibility",
    "traffic_density", "cause",
    "accident_severity"
]

for col in categorical_columns:
    df[col] = df[col].fillna("Unknown")

# Fill missing numerical values with median.
numerical_columns = df.select_dtypes(
    include=np.number
).columns

for col in numerical_columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].median())

# ==================================
# 5. HANDLE INVALID VALUES
# ==================================

df["hour"] = pd.to_numeric(df["hour"], errors="coerce")
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

# Remove records with invalid essential fields.
df = df.dropna(
    subset=["accident_id", "city", "state",
            "date", "hour", "latitude", "longitude"]
)

df = df[df["hour"].between(0, 23)]
df = df[df["latitude"].between(-90, 90)]
df = df[df["longitude"].between(-180, 180)]
df = df[df["vehicles_involved"] > 0]
df = df[df["casualties"] >= 0]
df = df[df["risk_score"].between(0, 1)]

# ==================================
# 6. HANDLE OUTLIERS
# ==================================

# Identify outliers using the IQR method.
# Do not delete accident records automatically.
outlier_columns = [
    "temperature",
    "vehicles_involved",
    "casualties"
]

for col in outlier_columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) | (df[col] > upper)
    ]

    print(f"{col} outliers identified:", len(outliers))

# ==================================
# 7. DATE CONVERSION
# ==================================

df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

df = df.dropna(subset=["date"])

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

# ==================================
# 8. DATA ENCODING
# ==================================

# One-hot encoding of selected categorical columns.
encoding_columns = [
    "road_type",
    "weather",
    "traffic_density",
    "accident_severity"
]

df_encoded = pd.get_dummies(
    df,
    columns=encoding_columns,
    dtype=int
)

# ==================================
# 9. SAVE CLEANED DATA
# ==================================

df.to_csv(output_file, index=False)

encoded_file = BASE_DIR / "dataset" / "encoded_accidents.csv"
df_encoded.to_csv(encoded_file, index=False)

print("\n========== CLEANING SUMMARY ==========")

print("Original records:", pd.read_csv(input_file).shape[0])
print("Cleaned records:", len(df))
print("Remaining missing values:", df.isnull().sum().sum())
print("Remaining duplicates:", df.duplicated().sum())

print("\nCleaned dataset saved:", output_file)
print("Encoded dataset saved:", encoded_file)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
