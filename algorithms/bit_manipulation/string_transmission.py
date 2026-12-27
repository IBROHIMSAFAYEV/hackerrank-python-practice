# HackerRank: String Transmission

import os
M = 10**9 + 7
def mobius(m):
    r = 1
    p = 2
    while m > 1:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return r
def solve(n, k, s):
    # polynomials packed in one big integer, W bytes per coefficient
    W = n // 8 + 2
    full = (1 << 8 * W * (k + 1)) - 1
    res = 0
    for m in range(1, n + 1):
        if n % m or mobius(m) == 0:
            continue
        d = n // m
        dp = 1
        for i in range(d):
            c = s[i::d].count('1')
            dp = ((dp << 8 * W * c) + (dp << 8 * W * (m - c))) & full
        raw = dp.to_bytes(W * (k + 1), 'little')
        tot = sum(int.from_bytes(raw[j:j + W], 'little') for j in range(0, len(raw), W))
        res += mobius(m) * tot
    return res % M
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    n, k = map(int, input().split())
    print(solve(n, k, input().strip()), file=out)
