# HackerRank: 2's complement

import os
def S(n):
    # ones in 0..n
    n += 1
    res = 0
    for b in range(33):
        res += (n >> (b + 1) << b) + max(0, (n & ((2 << b) - 1)) - (1 << b))
    return res
def N(m):
    # ones in -m..-1
    return 32 * m - S(m - 1)
def solve(a, b):
    if a >= 0:
        return S(b) - S(a - 1)
    if b < 0:
        return N(-a) - N(-b - 1)
    return N(-a) + S(b)
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    a, b = map(int, input().split())
    print(solve(a, b), file=out)
