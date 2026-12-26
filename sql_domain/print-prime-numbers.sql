-- HackerRank: Print Prime Numbers
-- https://www.hackerrank.com/challenges/print-prime-numbers/problem

WITH RECURSIVE numbers AS (
    SELECT 2 AS n
    UNION ALL
    SELECT n + 1
    FROM numbers
    WHERE n < 1000
)
SELECT GROUP_CONCAT(candidate.n ORDER BY candidate.n ASC SEPARATOR '&')
FROM numbers candidate
WHERE NOT EXISTS (
    SELECT 1
    FROM numbers divisor
    WHERE divisor.n * divisor.n <= candidate.n
      AND MOD(candidate.n, divisor.n) = 0
);
