-- HackerRank: SQL Project Planning
-- https://www.hackerrank.com/challenges/sql-projects/problem

WITH grouped_tasks AS (
    SELECT Start_Date,
           End_Date,
           TO_DAYS(Start_Date) - ROW_NUMBER() OVER (ORDER BY Start_Date) AS project_id
    FROM Projects
)
SELECT MIN(Start_Date) AS project_start, MAX(End_Date) AS project_end
FROM grouped_tasks
GROUP BY project_id
ORDER BY DATEDIFF(MAX(End_Date), MIN(Start_Date)) ASC, MIN(Start_Date) ASC;
