# HackerRank: Travel in HackerLand

import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, q = data[0], data[1], data[2]
    kinds = [None] + [{t} for t in data[3:3 + n]]
    base = 3 + n
    end = base + 3 * m
    us, vs, ws = data[base:end:3], data[base + 1:end:3], data[base + 2:end:3]
    INF = 1 << 60
    parent = [0] * (n + 1)
    linked = [INF] * (n + 1)   # when a root was attached to its parent
    size = [1] * (n + 1)
    # history of every root: (time, number of building types)
    when = [[0] for _ in range(n + 1)]
    types = [[1] for _ in range(n + 1)]
    weight = [0]
    for i in sorted(range(m), key=ws.__getitem__):
        a, b = us[i], vs[i]
        while parent[a]:
            a = parent[a]
        while parent[b]:
            b = parent[b]
        if a == b:
            continue
        if size[a] > size[b]:
            a, b = b, a
        now = len(weight)
        weight.append(ws[i])
        parent[a] = b
        linked[a] = now
        size[b] += size[a]
        small, big = kinds[a], kinds[b]
        if len(small) > len(big):
            small, big = big, small
        big |= small
        kinds[a] = None
        kinds[b] = big
        when[b].append(now)
        types[b].append(len(big))
    p = end
    for _ in range(q):
        x, y, k = data[p], data[p + 1], data[p + 2]
        p += 3
        joined = 0
        while x != y:
            if linked[x] <= linked[y]:
                a = x
                x = parent[x]
            else:
                a = y
                y = parent[y]
            joined = linked[a]
            if joined == INF:
                break
        if joined == INF:
            print(-1)
            continue
        res = -1
        while x:
            j = max(bisect_left(types[x], k), bisect_left(when[x], joined))
            if j < len(types[x]):
                res = weight[when[x][j]]
                break
            joined = max(joined, linked[x])
            x = parent[x]
        print(res)


main()
