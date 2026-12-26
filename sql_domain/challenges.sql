-- HackerRank: Challenges
-- https://www.hackerrank.com/challenges/challenges/problem

WITH challenge_counts AS (
    SELECT hacker_id, COUNT(*) AS challenge_count
    FROM Challenges
    GROUP BY hacker_id
),
count_stats AS (
    SELECT hacker_id,
           challenge_count,
           COUNT(*) OVER (PARTITION BY challenge_count) AS frequency,
           MAX(challenge_count) OVER () AS max_count
    FROM challenge_counts
)
SELECT h.hacker_id, h.name, cs.challenge_count
FROM count_stats cs
JOIN Hackers h ON h.hacker_id = cs.hacker_id
WHERE cs.frequency = 1
   OR cs.challenge_count = cs.max_count
ORDER BY cs.challenge_count DESC, h.hacker_id ASC;
