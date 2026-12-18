
from flask import Flask, render_template, jsonify
import sqlite3
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "road_accidents.db"


# Connect to SQLite database
def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Dashboard
@app.route("/dashboard")
def dashboard():

    connection = get_db_connection()

    # Total accidents
    total = connection.execute(
        "SELECT COUNT(*) FROM accidents"
    ).fetchone()[0]

    # Total casualties
    casualties = connection.execute(
        "SELECT SUM(casualties) FROM accidents"
    ).fetchone()[0] or 0

    # Total cities
    cities = connection.execute(
        "SELECT COUNT(DISTINCT city) FROM accidents"
    ).fetchone()[0]

    # Accidents by severity
    severity = connection.execute("""
        SELECT accident_severity, COUNT(*) AS total
        FROM accidents
        GROUP BY accident_severity
        ORDER BY total DESC
    """).fetchall()

    # Monthly accidents
    monthly = connection.execute("""
        SELECT month, COUNT(*) AS total
        FROM accidents
        GROUP BY month
        ORDER BY month
    """).fetchall()

    # Top 10 cities
    top_cities = connection.execute("""
        SELECT city, COUNT(*) AS total
        FROM accidents
        GROUP BY city
        ORDER BY total DESC
        LIMIT 10
    """).fetchall()

    # Top 10 accident causes
    causes = connection.execute("""
        SELECT cause, COUNT(*) AS total
        FROM accidents
        GROUP BY cause
        ORDER BY total DESC
        LIMIT 10
    """).fetchall()

    # Accidents by weather
    weather = connection.execute("""
        SELECT weather, COUNT(*) AS total
        FROM accidents
        GROUP BY weather
        ORDER BY total DESC
    """).fetchall()

    # Accidents by hour
    hourly = connection.execute("""
        SELECT hour, COUNT(*) AS total
        FROM accidents
        GROUP BY hour
        ORDER BY hour
    """).fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        total=total,
        casualties=casualties,
        cities=cities,
        severity=severity,
        monthly=monthly,
        top_cities=top_cities,
        causes=causes,
        weather=weather,
        hourly=hourly
    )


# REST API
@app.route("/api/accidents")
def accident_api():

    connection = get_db_connection()

    data = connection.execute("""
        SELECT accident_id, city, state, date, hour,
               weather, cause, accident_severity, casualties
        FROM accidents
        LIMIT 100
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in data])


# API summary
@app.route("/api/summary")
def summary_api():

    connection = get_db_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM accidents"
    ).fetchone()[0]

    severity = connection.execute("""
        SELECT accident_severity, COUNT(*) AS total
        FROM accidents
        GROUP BY accident_severity
    """).fetchall()

    connection.close()

    return jsonify({
        "total_accidents": total,
        "severity": [dict(row) for row in severity]
    })


if __name__ == "__main__":
    app.run(debug=True, port=5001)
