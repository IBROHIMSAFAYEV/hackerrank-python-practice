# HackerRank: Spheres
# https://www.hackerrank.com/challenges/spheres/problem

import sys
d = list(map(int, sys.stdin.read().split()))
for i in range(d[0]):
    v = d[1+14*i:15+14*i]
    R = v[0] + v[1]
    p = [v[8+j] - v[2+j] for j in range(3)]
    a = [v[11+j] - v[5+j] for j in range(3)]
    c = sum(x*x for x in p) - R*R
    b = sum(x*y for x, y in zip(p, a))
    A = sum(x*x for x in a)
    print("YES" if c <= 0 or (b < 0 and b*b >= A*c) else "NO")
