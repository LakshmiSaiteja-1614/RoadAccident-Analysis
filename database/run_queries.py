
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
db_file = BASE_DIR / "database" / "road_accidents.db"

connection = sqlite3.connect(db_file)
cursor = connection.cursor()

queries = [
    ("Total Accidents",
     "SELECT COUNT(*) FROM accidents"),

    ("Accidents by Severity",
     """SELECT accident_severity, COUNT(*)
        FROM accidents
        GROUP BY accident_severity"""),

    ("Top 10 Cities",
     """SELECT city, COUNT(*)
        FROM accidents
        GROUP BY city
        ORDER BY COUNT(*) DESC
        LIMIT 10"""),

    ("Accidents by Weather",
     """SELECT weather, COUNT(*)
        FROM accidents
        GROUP BY weather
        ORDER BY COUNT(*) DESC"""),

    ("Accidents by Hour",
     """SELECT hour, COUNT(*)
        FROM accidents
        GROUP BY hour
        ORDER BY hour""")
]

for title, query in queries:
    print("\n==========", title, "==========")
    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()
print("\nAll 5 SQL queries executed successfully!")
