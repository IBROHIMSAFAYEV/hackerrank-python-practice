# HackerRank: P-sequences

import sys, os
from itertools import accumulate
from operator import mul
def main():
    M = 10 ** 9 + 7
    n, P = map(int, sys.stdin.read().split())
    size = []
    x = 1
    while x <= P:
        e = P // (P // x)
        size.append(e - x + 1)
        x = e + 1
    # u_k[x] = sequences of k+1 numbers ending with x; the relation is symmetric,
    # so the total is sum over the middle element of u_a * u_b with a + b = n - 1
    u = [1] * len(size)
    a = (n - 1) // 2
    prev = u
    for step in range(n - 1 - a):
        prev = u
        u = [v % M for v in accumulate(map(mul, size, u))]
        u.reverse()
    o = u if a == n - 1 - a else prev
    return sum(s * (p * q % M) for s, p, q in zip(size, u, o)) % M
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
