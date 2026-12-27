# HackerRank: Sherlock and Planes
# https://www.hackerrank.com/challenges/sherlock-and-planes/problem

import sys
d = list(map(int, sys.stdin.read().split()))
for i in range(d[0]):
    p = d[1+12*i:13+12*i]
    a, b, c = ([p[3*j+t] - p[t] for t in range(3)] for j in (1, 2, 3))
    det = a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
    print("NO" if det else "YES")
