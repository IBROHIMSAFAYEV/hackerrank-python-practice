# HackerRank: Salary Blues
# https://www.hackerrank.com/challenges/salary-blues/problem

import sys
from math import gcd
D = list(map(int, sys.stdin.read().split()))
n, q = D[0], D[1]
a = D[2:2 + n]
g = 0
for v in a:
    g = gcd(g, abs(v - a[0]))
print("\n".join(str(gcd(g, a[0] + k)) for k in D[2 + n:2 + n + q]))
