# HackerRank: Xor love
# https://www.hackerrank.com/challenges/xor-love/problem

import sys
from itertools import accumulate
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    a = d[1:n + 1]
    m = d[n + 1]
    s = n + 2
    e = s + 3 * m
    K, P, R = d[s:e:3], d[s + 1:e:3], d[s + 2:e:3]
    res = [0] * m
    for b in range(20):
        bit = 1 << b
        pre = [0] + list(accumulate([(x >> b) & 1 for x in a]))
        for i in range(m):
            p = P[i] - 1
            r = R[i]
            o = pre[r] - pre[p]
            L = r - p
            c = o * (L - o)
            if K[i] & bit:
                c = L * (L - 1) // 2 - c
            res[i] += c << b
    print("\n".join(str(x % 1000000007) for x in res))
main()
