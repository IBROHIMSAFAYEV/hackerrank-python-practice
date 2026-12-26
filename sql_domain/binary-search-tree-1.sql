-- HackerRank: Binary Search Tree, Node Levels
-- https://www.hackerrank.com/challenges/binary-search-tree-1/problem

SELECT b.N,
       CASE
           WHEN b.P IS NULL THEN 'Root'
           WHEN EXISTS (SELECT 1 FROM BST c WHERE c.P = b.N) THEN 'Inner'
           ELSE 'Leaf'
       END
FROM BST b
ORDER BY b.N;
