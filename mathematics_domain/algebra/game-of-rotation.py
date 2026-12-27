# HackerRank: Game Of Rotation
# https://www.hackerrank.com/challenges/game-of-rotation/problem

import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]
a = d[1:n + 1]
s = sum(a)
p = sum(i * x for i, x in enumerate(a, 1))
best = p
for x in a:
    p += n * x - s
    if p > best:
        best = p
print(best)
