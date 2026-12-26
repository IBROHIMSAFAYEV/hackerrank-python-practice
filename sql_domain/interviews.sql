-- HackerRank: Interviews
-- https://www.hackerrank.com/challenges/interviews/problem

WITH submission_totals AS (
    SELECT challenge_id,
           SUM(total_submissions) AS total_submissions,
           SUM(total_accepted_submissions) AS total_accepted_submissions
    FROM Submission_Stats
    GROUP BY challenge_id
),
view_totals AS (
    SELECT challenge_id,
           SUM(total_views) AS total_views,
           SUM(total_unique_views) AS total_unique_views
    FROM View_Stats
    GROUP BY challenge_id
)
SELECT c.contest_id,
       c.hacker_id,
       c.name,
       COALESCE(SUM(s.total_submissions), 0) AS submissions,
       COALESCE(SUM(s.total_accepted_submissions), 0) AS accepted_submissions,
       COALESCE(SUM(v.total_views), 0) AS views_count,
       COALESCE(SUM(v.total_unique_views), 0) AS unique_views
FROM Contests c
JOIN Colleges co ON co.contest_id = c.contest_id
JOIN Challenges ch ON ch.college_id = co.college_id
LEFT JOIN submission_totals s ON s.challenge_id = ch.challenge_id
LEFT JOIN view_totals v ON v.challenge_id = ch.challenge_id
GROUP BY c.contest_id, c.hacker_id, c.name
HAVING submissions + accepted_submissions + views_count + unique_views > 0
ORDER BY c.contest_id ASC;
