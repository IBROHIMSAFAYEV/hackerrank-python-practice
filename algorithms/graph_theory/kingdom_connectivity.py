# HackerRank: Kingdom Connectivity

import sys


def reach(start, adj):
    seen = [False] * len(adj)
    seen[start] = True
    stack = [start]
    while stack:
        for v in adj[stack.pop()]:
            if not seen[v]:
                seen[v] = True
                stack.append(v)
    return seen


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    out = [[] for _ in range(n + 1)]
    inc = [[] for _ in range(n + 1)]
    for i in range(2, 2 + 2 * m, 2):
        out[data[i]].append(data[i + 1])
        inc[data[i + 1]].append(data[i])
    a = reach(1, out)
    b = reach(n, inc)
    good = [x and y for x, y in zip(a, b)]
    if not good[1]:
        print(0)
        return
    # only nodes lying on some 1 -> n route matter
    deg = [0] * (n + 1)
    for u in range(1, n + 1):
        if good[u]:
            for v in out[u]:
                if good[v]:
                    deg[v] += 1
    ways = [0] * (n + 1)
    ways[1] = 1
    order = [1] if deg[1] == 0 else []
    for u in order:
        for v in out[u]:
            if good[v]:
                ways[v] = (ways[v] + ways[u]) % 10 ** 9
                deg[v] -= 1
                if deg[v] == 0:
                    order.append(v)
    if len(order) < sum(good):
        print('INFINITE PATHS')
    else:
        print(ways[n])


main()
