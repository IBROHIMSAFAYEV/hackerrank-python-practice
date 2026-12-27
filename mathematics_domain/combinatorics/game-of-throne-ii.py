# HackerRank: Game Of Thrones - II
# https://www.hackerrank.com/challenges/game-of-throne-ii/problem

from collections import Counter
M = 10**9+7
s = input().strip()
n = len(s)//2
f = [1]*(n+1)
for i in range(1, n+1):
    f[i] = f[i-1]*i % M
r = f[n]
for v in Counter(s).values():
    r = r*pow(f[v//2], M-2, M) % M
print(r)
