# Road Accident Data Analysis

## Project Overview
Road Accident Data Analysis is a data analytics project that studies road accident patterns, locations, causes, weather conditions and severity.

The project uses Python, Pandas, Matplotlib, Seaborn, SQLite and Flask to process accident data and display useful insights through an interactive web dashboard.

## Objectives
- Analyze road accident frequency.
- Identify accident-prone cities.
- Study accident causes and severity.
- Analyze monthly and hourly accident patterns.
- Examine weather conditions associated with recorded accidents.
- Store and retrieve accident data using SQLite.
- Present results through an interactive dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Database storage |
| Flask | Web application |
| HTML and CSS | Frontend design |
| JavaScript and Chart.js | Interactive charts |
| Postman | API testing |

## Project Features
1. Dataset preprocessing and cleaning.
2. Missing-value handling.
3. Duplicate-record checking.
4. Exploratory Data Analysis (EDA).
5. Six visualizations in the web dashboard.
6. SQLite database integration.
7. Five SQL analysis queries.
8. Flask web application.
9. REST API endpoints.
10. Interactive accident analysis dashboard.

## Dashboard Visualizations
- Accidents by severity.
- Monthly accident trends.
- Top 10 accident cities.
- Top accident causes.
- Accidents by weather.
- Accidents by hour.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/accidents` | Retrieve accident records |
| GET | `/api/summary` | Retrieve accident summary |

## Project Structure

```text
Road_Accident_Analysis/
│
├── app.py
├── README.md
├── requirements.txt
│
├── dataset/
│   ├── raw_accidents.csv
│   ├── cleaned_accidents.csv
│   └── encoded_accidents.csv
│
├── preprocessing/
│   └── data_cleaning.py
│
├── analysis/
│   ├── eda.py
│   └── visualizations.py
│
├── database/
│   ├── create_database.py
│   ├── run_queries.py
│   ├── queries.sql
│   └── road_accidents.db
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── index.html
│   └── dashboard.html
│
└── presentation/
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Road_Accident_Analysis
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run data preprocessing

```bash
python3 preprocessing/data_cleaning.py
```

### 6. Create the database

```bash
python3 database/create_database.py
```

### 7. Run the Flask application

```bash
python3 app.py
```

### 8. Open the website

```text
http://127.0.0.1:5001
```

Dashboard:

```text
http://127.0.0.1:5001/dashboard
```

## Database
The project uses SQLite to store cleaned accident records in the `accidents` table.

Five SQL queries are used to analyze accident counts, severity, cities, weather and hourly patterns.

## API Testing
The REST API endpoints can be tested using Postman.

## Project Conclusion
This project demonstrates how data analytics and visualization can help understand road accident patterns. The dashboard presents useful information about accident frequency, causes, locations, severity and weather conditions.

## Future Enhancements
- Add interactive filters.
- Add geographical