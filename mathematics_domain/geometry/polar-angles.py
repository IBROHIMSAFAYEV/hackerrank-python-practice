# HackerRank: Polar Angles
# https://www.hackerrank.com/challenges/polar-angles/problem

from math import atan2, gcd, pi
def key(p):
    g = gcd(abs(p[0]), abs(p[1]))
    a = atan2(p[1] // g, p[0] // g)
    if a < 0:
        a += 2 * pi
    return (a, g)
n = int(input())
pts = [tuple(map(int, input().split())) for _ in range(n)]
pts.sort(key=key)
for p in pts:
    print(p[0], p[1])
