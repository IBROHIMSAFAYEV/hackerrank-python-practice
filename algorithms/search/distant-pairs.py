# HackerRank: Distant Pairs

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, c = data[0], data[1]
    pts = []
    for i in range(2, 2 + 2 * n, 2):
        x, y = data[i], data[i + 1]
        pts.append((x, y) if x < y else (y, x))
    pts.sort()
    present = [0] * (c + 2)
    for _, y in pts:
        present[y] = 1
    rank = [0] * (c + 2)
    for v in range(c + 1):
        rank[v + 1] = rank[v] + present[v]
    size = 1
    while size < rank[c + 1]:
        size *= 2
    INF = 10 ** 9

    def feasible(D):
        P = [p for p in pts if D <= p[1] - p[0] <= c - D]
        m = len(P)
        suf = [INF] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = min(suf[i + 1], P[i][1])
        tree = [INF] * (2 * size)
        j = m
        first = [m] * (c + 2)
        for i in range(m - 1, -1, -1):
            first[P[i][0]] = i
        for v in range(c, -1, -1):
            if first[v] > first[v + 1]:
                first[v] = first[v + 1]
        for i in range(m - 1, -1, -1):
            a, b = P[i]
            while j > 0 and P[j - 1][0] >= a + D:
                j -= 1
            x, y = P[j]
            v = rank[y] + size
            while v:
                tree[v] = x
                v >>= 1
            cap = c - D + a
            if suf[j] <= b - D:
                return True
            if b + D > c:
                continue
            if suf[first[b + D]] <= cap:
                return True
            if cap > c:
                cap = c
            l = rank[b + D] + size
            r = rank[cap + 1] + size
            lim = b - D
            while l < r:
                if l & 1:
                    if tree[l] <= lim:
                        return True
                    l += 1
                if r & 1:
                    r -= 1
                    if tree[r] <= lim:
                        return True
                l >>= 1
                r >>= 1
        return False

    lo, hi = 0, c // 4
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if feasible(mid):
            lo = mid
        else:
            hi = mid - 1
    print(lo)

main()
