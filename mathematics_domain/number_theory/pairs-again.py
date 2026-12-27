# HackerRank: Pairs Again
# https://www.hackerrank.com/challenges/pairs-again/problem

from bisect import bisect_right
n = int(input())
D = [[] for _ in range(n)]
for d in range(2, n):
    for l in D[d::d]:
        l.append(d)
res = 0
for a in range(1, (n + 1) // 2):
    s = set()
    for m in range(n - a, a, -a):
        l = D[m]
        s.update(l[bisect_right(l, a):])
    res += len(s)
print(res)
