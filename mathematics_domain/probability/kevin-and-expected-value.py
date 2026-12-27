# HackerRank: Kevin And Expected Value
# https://www.hackerrank.com/challenges/kevin-and-expected-value/problem

import sys
from math import sqrt
def main():
    d = list(map(int, sys.stdin.read().split()))[1:]
    M = 2000
    pre = [0.0] * (M + 1)
    for x in range(1, M + 1):
        pre[x] = pre[x-1] + sqrt(1 + 4 * x)
    out = []
    for n in d:
        k = n - 1
        if k <= M:
            s = pre[max(k, 0)]
        else:
            # Euler-Maclaurin from M to k
            u, v = 1 + 4 * M, 1 + 4 * k
            s = pre[M] + (v ** 1.5 - u ** 1.5) / 6 + (sqrt(v) - sqrt(u)) / 2 + (2 / sqrt(v) - 2 / sqrt(u)) / 12
        out.append("%.10f" % ((k + s) / 2 / n))
    print("\n".join(out))
main()
