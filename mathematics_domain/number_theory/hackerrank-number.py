# HackerRank: HackerRank Number
# https://www.hackerrank.com/challenges/hackerrank-number/problem

from math import gcd
A, B = map(int, input().split())
cntL = sumL = 0
for x in range(1, A + 1):
    ms = sorted(set(z // gcd(z, x) for z in range(x + 1, A + 1)))
    red = []
    for m in ms:
        if all(m % r for r in red):
            red.append(m)
    d = {1: 1}
    for m in red:
        nd = dict(d)
        for l, c in d.items():
            t = l * m // gcd(l, m)
            if t <= B:
                nd[t] = nd.get(t, 0) - c
        d = nd
    for l, c in d.items():
        k = B // l
        cntL += c * k
        sumL += c * x * l * (k * (k + 1) // 2)
q = B >> 5
s = set()
for b in set([0, q]):
    for y in range(max(1, b * 32), min(B, b * 32 + 31) + 1):
        for x in range(1, A + 1):
            s.add(x ^ y)
cntR = len(s)
sumR = sum(s)
if q > 1:
    lo, hi = 32, q * 32 - 1
    cntR += hi - lo + 1
    sumR += (lo + hi) * (hi - lo + 1) // 2
print(cntR * 10 ** (len(str(B)) + 1) * sumL + cntL * sumR)
