# HackerRank: Play on benders

import sys
from functools import reduce
from operator import xor

def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    out = [[] for _ in range(n + 1)]
    inn = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, read().split())
        out[u].append(v)
        inn[v].append(u)
    deg = list(map(len, out))
    g = [0] * (n + 1)
    q = [i for i in range(1, n + 1) if not deg[i]]
    for v in q:
        if out[v]:
            s = {g[u] for u in out[v]}
            x = 0
            while x in s:
                x += 1
            g[v] = x
        for u in inn[v]:
            deg[u] -= 1
            if not deg[u]:
                q.append(u)
    get = {str(i).encode(): g[i] for i in range(1, n + 1)}.__getitem__
    res = []
    for _ in range(int(read())):
        read()
        res.append('Bumi' if reduce(xor, map(get, read().split())) else 'Iroh')
    print('\n'.join(res))

main()
