
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

csv_file = BASE_DIR / "dataset" / "cleaned_accidents.csv"
db_file = BASE_DIR / "database" / "road_accidents.db"

# Load cleaned dataset
df = pd.read_csv(csv_file)

# Connect to SQLite database
connection = sqlite3.connect(db_file)

# Store data in a database table
df.to_sql(
    "accidents",
    connection,
    if_exists="replace",
    index=False
)

print("Database created successfully!")
print("Total records stored:", len(df))
print("Database location:", db_file)

connection.close()
