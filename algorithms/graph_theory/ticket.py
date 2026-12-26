# HackerRank: Ticket

import sys


def main():
    data = sys.stdin.read().split()
    n, m, k = map(int, data[:3])
    price = {}
    for i in range(3, 3 + 2 * k, 2):
        price[data[i]] = float(data[i + 1])
    who = data[3 + 2 * k:3 + 2 * k + n]
    # A window kept waiting from person i to the next one with the same
    # destination j saves 20%, but is busy for everybody in between, where
    # at most m - 1 windows may wait.  Choose the waits by max-cost flow.
    prev = [-1] * n
    last = {}
    keep = [False] * n        # keep[j]: j follows prev[j] at one window
    edges = []                # [from, to, capacity, cost]
    owner = {}
    for j, d in enumerate(who):
        if d in last:
            i = prev[j] = last[d]
            if j == i + 1:
                keep[j] = True
            else:
                owner[len(edges)] = j
                edges.append([i + 1, j, 1, -price[d]])
                edges.append([j, i + 1, 0, price[d]])
        last[d] = j
    for i in range(n):
        edges.append([i, i + 1, m, 0.0])
        edges.append([i + 1, i, 0, 0.0])
    for _ in range(m - 1):
        dist = [1e18] * (n + 1)
        dist[0] = 0.0
        via = [-1] * (n + 1)
        changed = True
        while changed:
            changed = False
            for e, (u, v, c, w) in enumerate(edges):
                if c and dist[u] + w < dist[v] - 1e-9:
                    dist[v] = dist[u] + w
                    via[v] = e
                    changed = True
        if dist[n] > -1e-9:
            break
        v = n
        while v:
            e = via[v]
            edges[e][2] -= 1
            edges[e ^ 1][2] += 1
            v = edges[e][0]
    for e, j in owner.items():
        if edges[e][2] == 0:
            keep[j] = True
    waits = [False] * n       # person whose window is held for later
    for j in range(n):
        if keep[j]:
            waits[prev[j]] = True
    free = set(range(1, m + 1))
    window = [0] * n
    end = {}
    total = 0.0
    for j, d in enumerate(who):
        w = window[prev[j]] if keep[j] else min(free)
        free.discard(w)
        window[j] = w
        total += price[d] * (0.8 if end.get(w) == d else 1.0)
        end[w] = d
        if not waits[j]:
            free.add(w)
    print(round(total, 6))
    print(*window, sep='\n')


main()
