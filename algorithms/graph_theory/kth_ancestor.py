# HackerRank: Kth Ancestor

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = 10 ** 5 + 1
    p = 1
    for _ in range(data[0]):
        parent = [0] * (N + 1)
        jump = [0] * (N + 1)   # skew-binary jump pointers
        depth = [-1] * (N + 1)
        depth[0] = 0

        def add(y, x):
            parent[x] = y
            d = depth[y]
            depth[x] = d + 1
            j = jump[y]
            if d - depth[j] == depth[j] - depth[jump[j]]:
                jump[x] = jump[j]
            else:
                jump[x] = y

        cnt = data[p]
        p += 1
        kids = {}
        for i in range(p, p + 2 * cnt, 2):
            kids.setdefault(data[i + 1], []).append(data[i])
        p += 2 * cnt
        order = [0]
        for u in order:
            for v in kids.get(u, ()):
                add(u, v)
                order.append(v)
        q = data[p]
        p += 1
        for _ in range(q):
            t = data[p]
            if t == 0:
                add(data[p + 1], data[p + 2])
                p += 3
            elif t == 1:
                depth[data[p + 1]] = -1
                p += 2
            else:
                x, k = data[p + 1], data[p + 2]
                p += 3
                goal = depth[x] - k
                if goal <= 0:
                    print(0)
                    continue
                while depth[x] > goal:
                    x = jump[x] if depth[jump[x]] >= goal else parent[x]
                print(x)


main()
