-- HackerRank: The Blunder
-- https://www.hackerrank.com/challenges/the-blunder/problem

SELECT CEIL(AVG(Salary) - AVG(CAST(REPLACE(Salary, '0', '') AS UNSIGNED)))
FROM EMPLOYEES;
