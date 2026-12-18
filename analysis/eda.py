
import pandas as pd
from pathlib import Path

# ==================================
# 1. LOAD CLEANED DATASET
# ==================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "cleaned_accidents.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"])

print("\n========== ROAD ACCIDENT ANALYSIS ==========")

# ==================================
# 2. TOTAL ACCIDENTS
# ==================================

print("\n1. TOTAL ACCIDENTS")

print("Total accidents:", len(df))

print("Total cities:", df["city"].nunique())

print("Total states:", df["state"].nunique())

print("Total casualties:", df["casualties"].sum())

# ==================================
# 3. ACCIDENTS BY SEVERITY
# ==================================

print("\n2. ACCIDENTS BY SEVERITY")

print(df["accident_severity"].value_counts())

# ==================================
# 4. ACCIDENTS BY STATE
# ==================================

print("\n3. TOP 10 ACCIDENT STATES")

print(df["state"].value_counts().head(10))

# ==================================
# 5. ACCIDENTS BY CITY
# ==================================

print("\n4. TOP 10 ACCIDENT CITIES")

print(df["city"].value_counts().head(10))

# ==================================
# 6. ACCIDENTS BY CAUSE
# ==================================

print("\n5. ACCIDENT CAUSES")

print(df["cause"].value_counts())

# ==================================
# 7. ACCIDENTS BY WEATHER
# ==================================

print("\n6. ACCIDENTS BY WEATHER")

print(df["weather"].value_counts())

# ==================================
# 8. ACCIDENTS BY ROAD TYPE
# ==================================

print("\n7. ACCIDENTS BY ROAD TYPE")

print(df["road_type"].value_counts())

# ==================================
# 9. MONTHLY ACCIDENT ANALYSIS
# ==================================

print("\n8. MONTHLY ACCIDENT ANALYSIS")

monthly = df.groupby(
    df["date"].dt.month
).size()

print(monthly)

# ==================================
# 10. ACCIDENTS BY HOUR
# ==================================

print("\n9. ACCIDENTS BY HOUR")

print(df["hour"].value_counts().sort_index())

# ==================================
# 11. WEEKEND VS WEEKDAY
# ==================================

print("\n10. WEEKEND VS WEEKDAY")

print(df["is_weekend"].value_counts())

# ==================================
# 12. FINAL SUMMARY
# ==================================

print("\n========== EDA COMPLETED ==========")

print("Total records analyzed:", len(df))

print("Average casualties per accident:",
      round(df["casualties"].mean(), 2))

print("Average vehicles involved:",
      round(df["vehicles_involved"].mean(), 2))
