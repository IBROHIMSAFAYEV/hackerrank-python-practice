-- HackerRank: Draw The Triangle 2
-- https://www.hackerrank.com/challenges/draw-the-triangle-2/problem

WITH RECURSIVE triangle AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1
    FROM triangle
    WHERE n < 20
)
SELECT RTRIM(REPEAT('* ', n))
FROM triangle
ORDER BY n ASC;
