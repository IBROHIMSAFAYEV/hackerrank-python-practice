# HackerRank: Power Calculation
# https://www.hackerrank.com/challenges/power-calculation/problem

import sys
d = list(map(int, sys.stdin.read().split()))
cache = {}
out = []
for t in range(d[0]):
    k, n = d[1 + 2 * t], d[2 + 2 * t]
    e = n if n < 20 else n % 20 + 20
    if e not in cache:
        pre = [0]
        for i in range(1, 101):
            pre.append(pre[-1] + pow(i, e, 100))
        cache[e] = pre
    pre = cache[e]
    out.append("%02d" % ((k // 100 * pre[100] + pre[k % 100]) % 100))
print("\n".join(out))
