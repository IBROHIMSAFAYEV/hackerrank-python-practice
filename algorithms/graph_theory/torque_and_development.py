# HackerRank: Roads and Libraries

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, m, lib, road = data[p:p + 4]
        p += 4
        parent = list(range(n + 1))
        comps = n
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
                comps -= 1
        p += 2 * m
        print(min(n * lib, comps * lib + (n - comps) * road))


main()
