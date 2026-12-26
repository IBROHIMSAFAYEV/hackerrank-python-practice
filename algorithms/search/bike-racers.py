# HackerRank: Bike Racers

import sys
sys.setrecursionlimit(10000)
data = list(map(int, sys.stdin.read().split()))
n, m, k = data[:3]
pts = list(zip(data[3::2], data[4::2]))
men, bikes = pts[:n], pts[n:n + m]
dist = [[(x - u) ** 2 + (y - v) ** 2 for u, v in bikes] for x, y in men]

def feasible(limit):
    adj = [sum(1 << j for j, d in enumerate(row) if d <= limit) for row in dist]
    owner = [-1] * m
    free = 0

    def augment(i):
        nonlocal free
        while True:
            opts = adj[i] & free
            if not opts:
                return False
            low = opts & -opts
            free ^= low
            j = low.bit_length() - 1
            if owner[j] < 0 or augment(owner[j]):
                owner[j] = i
                return True

    matched = 0
    for i in range(n):
        free = (1 << m) - 1
        if augment(i):
            matched += 1
            if matched >= k:
                return True
    return False

values = sorted({d for row in dist for d in row})
lo, hi = 0, len(values) - 1
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(values[mid]):
        hi = mid
    else:
        lo = mid + 1
print(values[lo])
