# HackerRank: Jim and his LAN Party

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, q = data[0], data[1], data[2]
    game = data[3:3 + n]
    need = [0] * (m + 1)
    for g in game:
        need[g] += 1
    ans = [0 if c == 1 else -1 for c in need]
    parent = list(range(n))
    count = [{g: 1} for g in game]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    p = 3 + n
    for wire in range(1, q + 1):
        a, b = find(data[p] - 1), find(data[p + 1] - 1)
        p += 2
        if a == b:
            continue
        if len(count[a]) > len(count[b]):
            a, b = b, a
        parent[a] = b
        big = count[b]
        for g, c in count[a].items():
            c += big.get(g, 0)
            big[g] = c
            if c == need[g] and ans[g] < 0:
                ans[g] = wire
        count[a] = None
    for g in range(1, m + 1):
        print(ans[g])


main()
