
-- Query 1: Total number of accidents
SELECT COUNT(*) AS total_accidents
FROM accidents;

-- Query 2: Accidents by severity
SELECT accident_severity, COUNT(*) AS total
FROM accidents
GROUP BY accident_severity
ORDER BY total DESC;

-- Query 3: Top 10 cities with the most accidents
SELECT city, COUNT(*) AS total_accidents
FROM accidents
GROUP BY city
ORDER BY total_accidents DESC
LIMIT 10;

-- Query 4: Accidents by weather condition
SELECT weather, COUNT(*) AS total_accidents
FROM accidents
GROUP BY weather
ORDER BY total_accidents DESC;

-- Query 5: Accidents by hour
SELECT hour, COUNT(*) AS total_accidents
FROM accidents
GROUP BY hour
ORDER BY hour;
