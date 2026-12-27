# HackerRank: Ichigo and Rooms
# https://www.hackerrank.com/challenges/ichigo-and-rooms/problem

import sys
from math import gcd
S = 100100
sv = bytearray([1]) * S
P = []
for i in range(2, S):
    if sv[i]:
        P.append(i)
        for j in range(i * i, S, i):
            sv[j] = 0
def fac(n):
    r = []
    for p in P:
        if p * p > n:
            break
        if n % p == 0:
            while n % p == 0:
                n //= p
            r.append(p)
    if n > 1:
        r.append(n)
    return r
def order(a, m):
    if m == 1:
        return 1
    ph = m
    for p in fac(m):
        ph = ph // p * (p - 1)
    o = ph
    for p in fac(ph):
        while o % p == 0 and pow(a, o // p, m) == 1:
            o //= p
    return o
data = list(map(int, sys.stdin.read().split()))
for t in range(data[0]):
    n, a = data[1 + 2 * t], data[2 + 2 * t]
    m = 2 * n + 1
    print(2 * n - order(2, m // gcd(m, abs(a))))
