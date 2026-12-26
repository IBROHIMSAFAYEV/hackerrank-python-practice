-- HackerRank: African Cities
-- https://www.hackerrank.com/challenges/african-cities/problem

SELECT ci.NAME
FROM CITY ci
JOIN COUNTRY co ON ci.COUNTRYCODE = co.CODE
WHERE co.CONTINENT = 'Africa';
