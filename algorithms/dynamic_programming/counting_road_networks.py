# HackerRank: Counting Road Networks

import sys
import decimal

P = 663224321
W = 24  # decimal digits per coefficient
ctx = decimal.getcontext()
ctx.prec = decimal.MAX_PREC
ctx.Emax = decimal.MAX_EMAX
ctx.Emin = decimal.MIN_EMIN

def pack(a):
    return decimal.Decimal(''.join(['%024d' % x for x in reversed(a)]))

def mul(a, b, n):
    # first n coefficients of a * b, through one huge decimal product
    s = format(pack(a) * pack(b), 'f').zfill((len(a) + len(b)) * W)
    e = len(s)
    return [int(s[e - i - W:e - i]) % P for i in range(0, n * W, W)]

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    qs = data[1:data[0] + 1]
    N = max(qs) + 1
    f = [1] * N
    for i in range(1, N):
        f[i] = f[i - 1] * i % P
    inv = [1] * N
    inv[-1] = pow(f[-1], P - 2, P)
    for i in range(N - 1, 0, -1):
        inv[i - 1] = inv[i] * i % P
    # G: exponential generating function of all labeled graphs
    G = [1] * N
    t = p = 1
    for i in range(1, N):
        t = t * p % P
        p = p * 2 % P
        G[i] = t * inv[i] % P
    # connected graphs: C = log G, so C' = G' / G
    R = [1]
    while len(R) < N:
        n = min(2 * len(R), N)
        E = mul(G[:n], R, n)
        E = [(-x) % P for x in E]
        E[0] = (E[0] + 2) % P
        R = mul(R, E, n)
    D = [G[i] * i % P for i in range(1, N)]
    C = mul(D, R[:N - 1], N - 1)
    print(*[C[q - 1] * f[q - 1] % P for q in qs], sep=chr(10))

main()
