# HackerRank: Array Construction

S = 200
K = 2000
MASK = (1 << (K + 1)) - 1
cache = {}

def table(n):
    if n not in cache:
        f = [[1] + [0] * S]
        for m in range(1, n + 1):
            row = f[-1][:]
            sh = m * (n - m)
            for s in range(m, S + 1):
                row[s] |= (row[s - m] << sh) & MASK
            f.append(row)
        cache[n] = f
    return cache[n]

def solve(n, s, k):
    f = table(n)
    if not (f[n][s] >> k) & 1:
        return [-1]
    res = []
    cur = 0
    for m in range(n, 0, -1):
        while not (f[m - 1][s] >> k) & 1:
            cur += 1
            s -= m
            k -= m * (n - m)
        res.append(cur)
    return res

for _ in range(int(input())):
    print(*solve(*map(int, input().split())))
