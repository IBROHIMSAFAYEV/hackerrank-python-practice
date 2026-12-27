# HackerRank: Tell the Average
# https://www.hackerrank.com/challenges/tell-the-average/problem

import sys
M = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
r = 1
for a in d[1:d[0] + 1]:
    r = r * (a + 1) % M
print((r - 1) % M)
