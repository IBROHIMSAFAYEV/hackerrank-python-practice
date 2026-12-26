-- HackerRank: Contest Leaderboard
-- https://www.hackerrank.com/challenges/contest-leaderboard/problem

WITH best_scores AS (
    SELECT hacker_id, challenge_id, MAX(score) AS best_score
    FROM Submissions
    GROUP BY hacker_id, challenge_id
)
SELECT h.hacker_id, h.name, SUM(b.best_score) AS total_score
FROM Hackers h
JOIN best_scores b ON b.hacker_id = h.hacker_id
GROUP BY h.hacker_id, h.name
HAVING SUM(b.best_score) > 0
ORDER BY total_score DESC, h.hacker_id ASC;
