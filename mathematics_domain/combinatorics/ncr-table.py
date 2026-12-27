# HackerRank: nCr table
# https://www.hackerrank.com/challenges/ncr-table/problem

import sys
M = 10**9
rows = [[1]]
for n in range(1, 1001):
    p = rows[-1]
    rows.append([1] + [(p[i] + p[i+1]) % M for i in range(n-1)] + [1])
d = sys.stdin.read().split()
for x in d[1:1+int(d[0])]:
    print(*rows[int(x)])
