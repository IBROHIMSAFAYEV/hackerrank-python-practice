-- HackerRank: 15 Days of Learning SQL
-- https://www.hackerrank.com/challenges/15-days-of-learning-sql/problem

WITH daily_submissions AS (
    SELECT submission_date,
           hacker_id,
           COUNT(*) AS submission_count
    FROM Submissions
    WHERE submission_date BETWEEN '2016-03-01' AND '2016-03-15'
    GROUP BY submission_date, hacker_id
),
ranked_daily AS (
    SELECT submission_date,
           hacker_id,
           ROW_NUMBER() OVER (
               PARTITION BY hacker_id
               ORDER BY submission_date
           ) AS days_active,
           ROW_NUMBER() OVER (
               PARTITION BY submission_date
               ORDER BY submission_count DESC, hacker_id ASC
           ) AS daily_rank
    FROM daily_submissions
),
daily_results AS (
    SELECT submission_date,
           SUM(CASE
                   WHEN days_active = DATEDIFF(submission_date, '2016-03-01') + 1 THEN 1
                   ELSE 0
               END) AS consistent_hackers,
           MAX(CASE WHEN daily_rank = 1 THEN hacker_id END) AS winner_id
    FROM ranked_daily
    GROUP BY submission_date
)
SELECT d.submission_date,
       d.consistent_hackers,
       d.winner_id,
       h.name
FROM daily_results d
JOIN Hackers h ON h.hacker_id = d.winner_id
ORDER BY d.submission_date ASC;
