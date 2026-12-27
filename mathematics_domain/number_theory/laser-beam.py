# HackerRank: Laser Beam
# https://www.hackerrank.com/challenges/laser-beam/problem

import sys
def main():
    MOD = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    T = d[0]
    mx = max(d[1:3 * T + 1:3])
    K = min(mx, max(1000, int(1.3 * mx ** (2 / 3.0)))) + 1
    J = [0] * (K + 1)
    comp = bytearray(K + 1)
    J[1] = 1
    pr = []
    for i in range(2, K + 1):
        if not comp[i]:
            pr.append(i)
            J[i] = (i * i - 1) % MOD
        for p in pr:
            t = i * p
            if t > K:
                break
            comp[t] = 1
            if i % p == 0:
                J[t] = J[i] * (p * p) % MOD
                break
            J[t] = J[i] * (p * p - 1) % MOD
    # small[x] = number of primitive vectors with max-norm <= x
    small = J
    for i in range(1, K + 1):
        small[i] = (small[i] * 24 + small[i - 1] + (2 if i == 1 else 0)) % MOD
    for c in range(T):
        N, M, D = d[1 + 3 * c:4 + 3 * c]
        big = [0] * (N // K + 2)
        for i in range(N // K + 1, 0, -1):
            v = N // i
            if v <= K:
                continue
            w = (2 * v + 1) % MOD
            s = w * w % MOD * w % MOD - 1
            l = 2
            while l <= v:
                q = v // l
                e = v // q
                h = small[q] if q <= K else big[i * l]
                s -= (e - l + 1) * h % MOD
                l = e + 1
            big[i] = s % MOD
        ans = 0
        l = 1
        prev = 0
        while l <= N:
            q = N // l
            if q < M:
                break
            e = N // q
            cur = small[e] if e <= K else big[q]
            if q % D == 0:
                ans += cur - prev
            prev = cur
            l = e + 1
        print(ans % MOD)
main()
