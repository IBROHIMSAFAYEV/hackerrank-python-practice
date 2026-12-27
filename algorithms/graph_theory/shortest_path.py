# HackerRank: Find the Path

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    # a[c][r]
    a = [data[2 + c:2 + n * m:m] for c in range(m)]
    R = range(n)
    INF = 1 << 40

    # All distances leave out the first cell and include the last one.
    def close(mat):
        for k in R:
            mk = mat[k]
            for i in R:
                x = mat[i][k]
                mat[i] = [p if p < x + q else x + q for p, q in zip(mat[i], mk)]
        return mat

    def sweep(order):
        # distances inside a column using only columns seen so far
        res = [None] * m
        prev = None
        for c in order:
            col = a[c]
            mat = [[INF] * n for _ in R]
            for i in R:
                mat[i][i] = 0
                if i + 1 < n:
                    mat[i][i + 1] = col[i + 1]
                    mat[i + 1][i] = col[i]
            if prev is not None:
                pc, pm = prev
                for i in R:
                    base = a[pc][i]
                    mat[i] = [min(x, base + y + z)
                              for x, y, z in zip(mat[i], pm[i], col)]
            res[c] = close(mat)
            prev = (c, mat)
        return res

    left = sweep(range(m))
    right = sweep(range(m - 1, -1, -1))
    full = [close([list(map(min, x, y)) for x, y in zip(l, r)])
            for l, r in zip(left, right)]
    # step[c]: enter column c from a neighbour in row k, end in row j;
    # stored by j for the min-plus products below
    step = [[[a[c][k] + full[c][k][j] for k in R] for j in R]
            for c in range(m)]

    p = 2 + n * m
    q = data[p]
    p += 1
    ans = [0] * q
    todo = []
    for i in range(q):
        r1, c1, r2, c2 = data[p:p + 4]
        p += 4
        todo.append((c1, r1, c2, r2, i) if c1 <= c2 else (c2, r2, c1, r1, i))
    stack = [(0, m - 1, todo)]
    dist = [None] * m
    while stack:
        l, r, qs = stack.pop()
        if not qs:
            continue
        mid = (l + r) // 2
        lq = [x for x in qs if x[2] < mid]
        rq = [x for x in qs if x[0] > mid]
        stack.append((l, mid - 1, lq))
        stack.append((mid + 1, r, rq))
        here = [x for x in qs if x[0] <= mid <= x[2]]
        if not here:
            continue
        # dist[c][j][i]: from row i of column mid to row j of column c
        dist[mid] = [[full[mid][i][j] for i in R] for j in R]
        for cols in (range(mid + 1, max(x[2] for x in here) + 1),
                     range(mid - 1, min(x[0] for x in here) - 1, -1)):
            cur = dist[mid]
            for c in cols:
                rows = list(zip(*cur))
                cur = [[min(map(int.__add__, row, sj)) for row in rows]
                       for sj in step[c]]
                dist[c] = cur
        am = a[mid]
        for c1, r1, c2, r2, i in here:
            ans[i] = min(map(sum, zip(dist[c1][r1], dist[c2][r2], am)))
    print(*ans, sep='\n')


main()
