
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================
# 1. LOAD DATASET
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "dataset" / "cleaned_accidents.csv")

df["date"] = pd.to_datetime(df["date"])

# Create images folder
IMAGE_DIR = BASE_DIR / "static" / "images"
IMAGE_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

print("Creating Road Accident Visualizations...")

# =====================================
# 2. ACCIDENTS BY SEVERITY
# =====================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="accident_severity",
    hue="accident_severity",
    legend=False
)

plt.title("Road Accidents by Severity")
plt.xlabel("Accident Severity")
plt.ylabel("Number of Accidents")
plt.tight_layout()

plt.savefig(IMAGE_DIR / "severity.png", dpi=150)
plt.close()

# =====================================
# 3. MONTHLY ACCIDENT TREND
# =====================================

monthly = df.groupby(
    df["date"].dt.month
).size()

monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))

sns.lineplot(
    x=monthly.index,
    y=monthly.values,
    marker="o"
)

plt.title("Monthly Road Accident Trends")
plt.xlabel("Month")
plt.ylabel("Number of Accidents")
plt.xticks(range(1, 13))
plt.tight_layout()

plt.savefig(IMAGE_DIR / "monthly_trend.png", dpi=150)
plt.close()

# =====================================
# 4. ACCIDENTS BY CAUSE
# =====================================

cause_data = df["cause"].value_counts().head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=cause_data.values,
    y=cause_data.index,
    hue=cause_data.index,
    legend=False
)

plt.title("Top Accident Causes")
plt.xlabel("Number of Accidents")
plt.ylabel("Accident Cause")
plt.tight_layout()

plt.savefig(IMAGE_DIR / "accident_causes.png", dpi=150)
plt.close()

# =====================================
# 5. TOP 10 ACCIDENT CITIES
# =====================================

city_data = df["city"].value_counts().head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=city_data.values,
    y=city_data.index,
    hue=city_data.index,
    legend=False
)

plt.title("Top 10 Accident-Prone Cities")
plt.xlabel("Number of Accidents")
plt.ylabel("City")
plt.tight_layout()

plt.savefig(IMAGE_DIR / "accident_cities.png", dpi=150)
plt.close()

# =====================================
# 6. ACCIDENTS BY HOUR
# =====================================

hour_data = df["hour"].value_counts().sort_index()

plt.figure(figsize=(11, 5))

sns.barplot(
    x=hour_data.index,
    y=hour_data.values
)

plt.title("Accidents by Hour of Day")
plt.xlabel("Hour (0-23)")
plt.ylabel("Number of Accidents")
plt.tight_layout()

plt.savefig(IMAGE_DIR / "accidents_by_hour.png", dpi=150)
plt.close()

# =====================================
# 7. ACCIDENTS BY WEATHER
# =====================================

weather_data = df["weather"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    weather_data.values,
    labels=weather_data.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Accidents by Weather Conditions")
plt.tight_layout()

plt.savefig(IMAGE_DIR / "weather_analysis.png", dpi=150)
plt.close()

# =====================================
# 8. COMPLETION
# =====================================

print("\nALL 6 VISUALIZATIONS CREATED!")

print("Saved location:", IMAGE_DIR)

for file in IMAGE_DIR.glob("*.png"):
    print(file.name)
