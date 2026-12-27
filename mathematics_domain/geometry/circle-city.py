# HackerRank: Circle City
# https://www.hackerrank.com/challenges/circle-city/problem

import sys
N = 44800
sv = bytearray([1])*(N+1)
pr = []
for i in range(2, N+1):
    if sv[i]:
        pr.append(i)
        for j in range(i*i, N+1, i):
            sv[j] = 0
def r2(d):
    r = 4
    for p in pr:
        if p*p > d:
            break
        if d % p == 0:
            e = 0
            while d % p == 0:
                d //= p; e += 1
            if p % 4 == 1:
                r *= e+1
            elif p % 4 == 3 and e % 2:
                return 0
    if d > 1:
        if d % 4 == 3:
            return 0
        if d % 4 == 1:
            r *= 2
    return r
d = list(map(int, sys.stdin.read().split()))
for i in range(d[0]):
    print("possible" if r2(d[1+2*i]) <= d[2+2*i] else "impossible")
