# HackerRank: Hyperrectangle GCD
# https://www.hackerrank.com/challenges/hyperrectangle-gcd/problem

import sys
def main():
    M = 10**9 + 7
    B = 320
    N = 100001
    D = list(map(int, sys.stdin.buffer.read().split()))
    phi = list(range(N))
    for p in range(2, N):
        if phi[p] == p:
            for k in range(p, N, p):
                phi[k] -= phi[k] // p
    # discrete logs base 5 of 1..B+1 (baby-step giant-step)
    S = 1 << 17
    T = {}
    x = 1
    for i in range(S):
        T[x] = i
        x = x * 5 % M
    g = pow(x, M - 2, M)
    L = [0] * (B + 2)
    for v in range(2, B + 2):
        p = 2
        while p * p <= v and v % p:
            p += 1
        if p * p <= v:
            L[v] = (L[p] + L[v // p]) % (M - 1)
            continue
        x = v
        k = 0
        while x not in T:
            x = x * g % M
            k += 1
        L[v] = k * S + T[x]
    K = 1 << 15
    lo = [1] * K
    for i in range(1, K):
        lo[i] = lo[i - 1] * 5 % M
    g = lo[-1] * 5 % M
    hi = [1] * K
    for i in range(1, K):
        hi[i] = hi[i - 1] * g % M
    dl = [0, 0] + [L[v - 1] - L[v] for v in range(2, B + 2)]
    pos = 1
    out = []
    for _ in range(D[0]):
        k = D[pos]
        cnt = {}
        for i in range(pos + 1, pos + 1 + k):
            cnt[D[i]] = cnt.get(D[i], 0) + 1
        a = D[pos + 1:pos + 1 + k]
        pos += 1 + k
        mn = min(a)
        res = 0
        for d in range(1, min(B, mn) + 1):
            r = phi[d]
            for x in a:
                r = r * (x // d) % M
            res += r
        if mn > B:
            ev = [0] * (mn + 2)
            s = 0
            for u, c in cnt.items():
                q = u // (B + 1)
                s += L[q] * c
                for v in range(2, q + 1):
                    e = u // v + 1
                    if B + 1 < e <= mn:
                        ev[e] += dl[v] * c
            for d in range(B + 1, mn + 1):
                s += ev[d]
                t = s % (M - 1)
                res += hi[t >> 15] * lo[t & 32767] % M * phi[d] % M
        out.append(res % M)
    print("\n".join(map(str, out)))
main()
