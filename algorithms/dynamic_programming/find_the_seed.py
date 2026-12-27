# HackerRank: Find the Seed

import sys, os
from operator import mul
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    n, K = d[0], d[1]
    v = d[2:2 + n]
    c = d[2 + n:2 + 2 * n]
    # (F(t),...,F(t-n+1)) -> (F(t-1),...,F(t-n))
    A = [[1 if j == i + 1 else 0 for j in range(n)] for i in range(n)]
    iv = pow(c[-1], M - 2, M)
    A[n - 1] = [iv] + [-c[i] * iv % M for i in range(n - 1)]
    e = K - (n - 1)
    while e:
        if e & 1:
            v = [sum(map(mul, r, v)) % M for r in A]
        e >>= 1
        if e:
            T = list(zip(*A))
            A = [[sum(map(mul, r, t)) % M for t in T] for r in A]
    return ' '.join(map(str, v))
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
