-- HackerRank: Draw The Triangle 1
-- https://www.hackerrank.com/challenges/draw-the-triangle-1/problem

WITH RECURSIVE triangle AS (
    SELECT 20 AS n
    UNION ALL
    SELECT n - 1
    FROM triangle
    WHERE n > 1
)
SELECT RTRIM(REPEAT('* ', n))
FROM triangle
ORDER BY n DESC;
