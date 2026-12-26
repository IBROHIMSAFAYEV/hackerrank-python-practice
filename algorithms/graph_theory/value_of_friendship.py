# HackerRank: The Value of Friendship

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, m = data[p], data[p + 1]
        p += 2
        parent = list(range(n + 1))
        size = [1] * (n + 1)
        for i in range(p, p + 2 * m, 2):
            a, b = data[i], data[i + 1]
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            while parent[b] != b:
                parent[b] = parent[parent[b]]
                b = parent[b]
            if a != b:
                parent[a] = b
                size[b] += size[a]
        p += 2 * m
        # Build the largest components first, redundant edges last.
        total = 0
        base = 0
        extra = m
        for s in sorted((size[x] for x in range(1, n + 1)
                         if parent[x] == x and size[x] > 1), reverse=True):
            # sum of k(k-1) for k = 2..s
            total += (s - 1) * s * (s + 1) // 3 + base * (s - 1)
            base += s * (s - 1)
            extra -= s - 1
        print(total + extra * base)


main()
