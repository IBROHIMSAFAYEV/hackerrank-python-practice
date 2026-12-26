# HackerRank: Inverse RMQ

from collections import Counter
from bisect import bisect_right

def solve(n, vals):
    c = Counter(vals)
    if len(c) != n:
        return None
    k = n.bit_length() - 1
    g = [[] for _ in range(k + 2)]
    for v in sorted(c):
        if c[v] > k + 1:
            return None
        g[c[v]].append(v)
    if len(g[k + 1]) != 1:
        return None
    level = g[k + 1]
    res = list(level)
    for d in range(1, k + 1):
        new = g[k + 1 - d]
        if len(new) != len(level):
            return None
        nxt = []
        for p in level:
            i = bisect_right(new, p)
            if i == len(new):
                return None
            nxt.append(p)
            nxt.append(new.pop(i))
        level = nxt
        res += level
    return res

n = int(input())
r = solve(n, list(map(int, input().split())))
if r is None:
    print('NO')
else:
    print('YES')
    print(*r)
