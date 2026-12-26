# HackerRank: Unique Divide And Conquer

import sys, os
from operator import mul
def main():
    n, M = map(int, sys.stdin.read().split())
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % M
    inv = [pow(x, M - 2, M) for x in fact]
    # c[s] = s*T(s)/s!, full[m] = [x^m] exp(sum c[s] x^s)
    c = [0]
    sc = [0]
    full = [1]
    T = 0
    for v in range(1, n + 1):
        m = v - 1
        if m:
            full.append(sum(map(mul, sc[1:], reversed(full))) * pow(m, M - 2, M) % M)
        x = full[m]
        lo = (v + 1) // 2  # forbidden component sizes: 2s >= v
        if lo <= m:
            x -= sum(map(mul, c[lo:m + 1], full[m - lo::-1]))
        T = x % M * fact[m] % M * v % M
        c.append(T * v % M * inv[v] % M)
        sc.append(c[v] * v % M)
    return T
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
