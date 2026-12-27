# HackerRank: Mehta and the Typical Supermarket
# https://www.hackerrank.com/challenges/mehta-and-the-typical-supermarket/problem

import sys
from math import gcd
d = list(map(int, sys.stdin.read().split()))
n = d[0]
a = sorted(set(d[1:n+1]))
a = [x for x in a if not any(x % y == 0 for y in a if y < x)]
c = {}
for x in a:
    new = dict(c)
    new[x] = new.get(x, 0) + 1
    for l, v in c.items():
        m = l//gcd(l, x)*x
        if m <= 10**18:
            new[m] = new.get(m, 0) - v
    c = {l: v for l, v in new.items() if v}
it = list(c.items())
D = d[n+1]
for i in range(D):
    L, R = d[n+2+2*i], d[n+3+2*i]
    print(sum(v*(R//l - (L-1)//l) for l, v in it))
