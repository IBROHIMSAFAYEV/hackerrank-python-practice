# HackerRank: The Triplets
# https://www.hackerrank.com/challenges/the-triplets/problem

import sys
from math import isqrt
M = 10**9 + 7

def find(f2, f3, f4):
    best = None
    for c in range(isqrt(f2), 2, -1):
        s = f2 - c * c
        if s < 5:
            continue
        if s >= 2 * c * c:
            break
        u = f4 - c ** 4
        disc = 2 * u - s * s  # (b^2 - a^2)^2
        if disc <= 0:
            continue
        D = isqrt(disc)
        if D * D != disc or (s - D) % 2 or s <= D:
            continue
        a2, b2 = (s - D) // 2, (s + D) // 2
        a, b = isqrt(a2), isqrt(b2)
        if a * a != a2 or b * b != b2 or not (0 < a < b < c):
            continue
        if a ** 3 + b ** 3 + c ** 3 != f3:
            continue
        if best is None or (a, b, c) < best:
            best = (a, b, c)
    return best

def geo(x, l, r):
    if x == 1:
        return (r - l + 1) % M
    return (pow(x, r + 1, M) - pow(x, l, M)) * pow(x - 1, M - 2, M) % M

d = list(map(int, sys.stdin.read().split()))
memo = {}
for i in range(d[0]):
    f2, f3, f4, l, r = d[1 + 5 * i:6 + 5 * i]
    key = (f2, f3, f4)
    if key not in memo:
        memo[key] = find(f2, f3, f4)
    print(sum(geo(x, l, r) for x in memo[key]) % M)
