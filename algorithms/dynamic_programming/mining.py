# HackerRank: Mining

import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    n, k = data[0], data[1]
    x = data[2::2][:n]
    w = data[3::2][:n]
    W = [0]
    S = [0]
    for a, b in zip(x, w):
        W.append(W[-1] + b)
        S.append(S[-1] + a * b)
    B = 1 << 13

    def add(M, C, h, m, c):
        # slopes non-increasing, min queries with non-decreasing argument
        while len(M) > h:
            if M[-1] == m:
                if C[-1] <= c:
                    return
                M.pop()
                C.pop()
                continue
            if len(M) - h >= 2 and (c - C[-2]) * (M[-2] - M[-1]) <= (C[-1] - C[-2]) * (M[-2] - m):
                M.pop()
                C.pop()
                continue
            break
        M.append(m)
        C.append(c)

    def run(lam):
        pen = lam * B + 1
        M1, C1, h1 = [0], [0], 0   # covered prefixes
        M2, C2, h2 = [], [], 0     # open facilities
        g = 0
        for j in range(n):
            q = x[j]
            while h1 + 1 < len(M1) and M1[h1 + 1] * q + C1[h1 + 1] <= M1[h1] * q + C1[h1]:
                h1 += 1
            f = M1[h1] * q + C1[h1] + (q * W[j] - S[j]) * B + pen
            add(M2, C2, h2, -q * B, f + (q * W[j + 1] - S[j + 1]) * B)
            q = W[j + 1]
            while h2 + 1 < len(M2) and M2[h2 + 1] * q + C2[h2 + 1] <= M2[h2] * q + C2[h2]:
                h2 += 1
            g = M2[h2] * q + C2[h2] + S[j + 1] * B
            add(M1, C1, h1, -W[j + 1] * B, g + S[j + 1] * B)
        return g // B, g % B

    lo, hi = 0, S[n] * 2 + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if run(mid)[1] <= k:
            hi = mid
        else:
            lo = mid + 1
    print(run(lo)[0] - lo * k)

main()
