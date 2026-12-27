# HackerRank: Manasa and Calculations
# https://www.hackerrank.com/challenges/manasa-and-calculations/problem

import sys
M = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
r = 1
same = True
for i in range(d[0]):
    p, b, q = d[1 + 3 * i:4 + 3 * i]
    if b == q:
        r = r * pow(p, b, M) % M
    else:
        same = False
        r = r * (pow(p, b, M) + pow(p, q, M)) % M
print(r * 2 % M if same else r)
