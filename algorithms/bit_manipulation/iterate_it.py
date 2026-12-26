# HackerRank: Iterate It

import os
from math import gcd
from functools import reduce
def solve(a):
    A = set(a)
    rep = 0
    while A:
        g = reduce(gcd, A)
        m = max(A) // g
        if len(A) == m:
            return rep + m
        rep += 1
        if len(A) < 80:
            A = {x - y for x in A for y in A if x > y}
        else:
            bits = 0
            for x in A:
                bits |= 1 << (x // g)
            res = 0
            for x in A:
                res |= bits >> (x // g)
            s = bin(res >> 1)[:1:-1]
            A = {(i + 1) * g for i, ch in enumerate(s) if ch == '1'}
    return rep
n = int(input())
a = list(map(int, input().split()))
print(solve(a), file=open(os.environ['OUTPUT_PATH'], 'w'))
