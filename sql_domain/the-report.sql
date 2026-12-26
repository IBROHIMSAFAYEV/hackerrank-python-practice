-- HackerRank: The Report
-- https://www.hackerrank.com/challenges/the-report/problem

SELECT CASE WHEN g.Grade >= 8 THEN s.Name ELSE NULL END AS display_name,
       g.Grade,
       s.Marks
FROM Students s
JOIN Grades g ON s.Marks BETWEEN g.Min_Mark AND g.Max_Mark
ORDER BY g.Grade DESC, display_name ASC, s.Marks ASC;
