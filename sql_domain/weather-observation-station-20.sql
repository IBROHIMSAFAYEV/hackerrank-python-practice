-- HackerRank: Weather Observation Station 20
-- https://www.hackerrank.com/challenges/weather-observation-station-20/problem

WITH ordered_latitudes AS (
    SELECT LAT_N,
           ROW_NUMBER() OVER (ORDER BY LAT_N) AS rn,
           COUNT(*) OVER () AS total_rows
    FROM STATION
)
SELECT ROUND(AVG(LAT_N), 4)
FROM ordered_latitudes
WHERE rn IN ((total_rows + 1) DIV 2, (total_rows + 2) DIV 2);
