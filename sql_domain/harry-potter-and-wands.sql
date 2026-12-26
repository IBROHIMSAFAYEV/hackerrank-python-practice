-- HackerRank: Harry Potter and Wands
-- https://www.hackerrank.com/challenges/harry-potter-and-wands/problem

WITH eligible_wands AS (
    SELECT w.id,
           p.age,
           w.coins_needed,
           w.power,
           MIN(w.coins_needed) OVER (PARTITION BY p.age, w.power) AS min_coins
    FROM Wands w
    JOIN Wands_Property p ON p.code = w.code
    WHERE p.is_evil = 0
)
SELECT id, age, coins_needed, power
FROM eligible_wands
WHERE coins_needed = min_coins
ORDER BY power DESC, age DESC;
