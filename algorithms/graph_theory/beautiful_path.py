# HackerRank: Minimum Penalty Path

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    for i in range(2, 2 + 3 * m, 3):
        u, v, c = data[i], data[i + 1], data[i + 2]
        adj[u].append((v, c))
        adj[v].append((u, c))
    a, b = data[2 + 3 * m], data[3 + 3 * m]

    def reach(mask):
        seen = [False] * (n + 1)
        seen[a] = True
        stack = [a]
        while stack:
            u = stack.pop()
            if u == b:
                return True
            for v, c in adj[u]:
                if c | mask == mask and not seen[v]:
                    seen[v] = True
                    stack.append(v)
        return False

    # Drop bits from the most significant down while b stays reachable.
    mask = 1023
    if not reach(mask):
        print(-1)
        return
    for bit in range(9, -1, -1):
        if reach(mask & ~(1 << bit)):
            mask &= ~(1 << bit)
    print(mask)


main()
