# HackerRank: Liars

import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    n, m = data[0], data[1]
    # prefix sums S as difference constraints: S[v] - S[u] <= w
    edges = []
    for i in range(1, n + 1):
        edges.append((i - 1, i, 1))
        edges.append((i, i - 1, 0))
    for i in range(2, 2 + 3 * m, 3):
        a, b, c = data[i], data[i + 1], data[i + 2]
        edges.append((a - 1, b, c))
        edges.append((b, a - 1, -c))

    def shortest(s, t):
        dist = [10 ** 9] * (n + 1)
        dist[s] = 0
        changed = True
        while changed:
            changed = False
            for u, v, w in edges:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    changed = True
        return dist[t]

    print(-shortest(n, 0), shortest(0, n))


main()
