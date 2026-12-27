# HackerRank: Introduction to Representation Theory
# https://www.hackerrank.com/challenges/introduction-to-representation-theory/problem

import sys
from math import cos, sin, pi
d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
a = list(map(float, d[2:2+2*m:2]))
b = list(map(float, d[3:2+2*m:2]))
C = [cos(2*pi*j/m) for j in range(m)]
S = [sin(2*pi*j/m) for j in range(m)]
o = []
for j in range(m):
    t = 0.0
    i = 0
    for x, y in zip(a, b):
        t += x*C[i] + y*S[i]
        i += j
        if i >= m:
            i -= m
    k = int(round(t/m))
    if k > 0:
        o += ['%.15f %.15f' % (C[j], S[j])]*k
print('\n'.join(o))
