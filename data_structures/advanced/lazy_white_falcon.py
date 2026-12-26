# HackerRank: Lazy White Falcon

import sys

def decompose(n, data, p):
    adj = [[] for _ in range(n)]
    for i in range(p, p + 2 * (n - 1), 2):
        u, v = data[i], data[i + 1]
        adj[u].append(v)
        adj[v].append(u)
    parent = [-1] * n
    depth = [0] * n
    order = [0]
    for u in order:
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                depth[v] = depth[u] + 1
                order.append(v)
    size = [1] * n
    heavy = [-1] * n
    for u in reversed(order):
        q = parent[u]
        if q >= 0:
            size[q] += size[u]
            if heavy[q] < 0 or size[u] > size[heavy[q]]:
                heavy[q] = u
    head = [0] * n
    pos = [0] * n
    now = 0
    for u in order:
        if parent[u] < 0 or heavy[parent[u]] != u:
            h = u
            while u >= 0:
                head[u] = h
                pos[u] = now
                now += 1
                u = heavy[u]
    return parent, depth, head, pos

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]
    parent, depth, head, pos = decompose(n, data, 2)
    value = [0] * n
    tree = [0] * (n + 1)
    out = []
    for p in range(2 * n, 2 * n + 3 * q, 3):
        u, v = data[p + 1], data[p + 2]
        if data[p] == 1:
            d = v - value[u]
            value[u] = v
            i = pos[u] + 1
            while i <= n:
                tree[i] += d
                i += i & -i
            continue
        total = 0
        while True:
            a, b = head[u], head[v]
            if a == b:
                l, r = pos[u], pos[v]
                if l > r:
                    l, r = r, l
            elif depth[a] > depth[b]:
                l, r = pos[a], pos[u]
                u = parent[a]
            else:
                l, r = pos[b], pos[v]
                v = parent[b]
            r += 1
            while r > l:
                total += tree[r]
                r &= r - 1
            while l > r:
                total -= tree[l]
                l &= l - 1
            if a == b:
                break
        out.append(total)
    print(*out, sep=chr(10))

main()
