# HackerRank: Kruskal (MST): Really Special Subtree

import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    us = data[2:2 + 3 * m:3]
    vs = data[3:2 + 3 * m:3]
    ws = list(map(int, data[4:2 + 3 * m:3]))
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    left = n - 1
    for i in sorted(range(m), key=ws.__getitem__):
        a, b = find(int(us[i])), find(int(vs[i]))
        if a != b:
            parent[a] = b
            total += ws[i]
            left -= 1
            if left == 0:
                break
    print(total)


main()
