# HackerRank: Sherlock and Probability
# https://www.hackerrank.com/challenges/sherlock-and-probability/problem

import sys
from math import gcd
d = sys.stdin.read().split()
for t in range(int(d[0])):
    n = int(d[1 + 3 * t]); k = int(d[2 + 3 * t]); s = d[3 + 3 * t]
    p = [i for i, c in enumerate(s) if c == '1']
    j = 0; c = len(p)
    for i, x in enumerate(p):
        while x - p[j] > k:
            j += 1
        c += 2 * (i - j)
    g = gcd(c, n * n)
    print("%d/%d" % (c // g, n * n // g))
