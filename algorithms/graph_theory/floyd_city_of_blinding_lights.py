# HackerRank: Floyd : City of Blinding Lights

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    INF = 10 ** 9
    d = [[INF] * n for _ in range(n)]
    p = 2
    for _ in range(m):
        d[data[p] - 1][data[p + 1] - 1] = data[p + 2]
        p += 3
    for i in range(n):
        d[i][i] = 0
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            a = di[k]
            if a < INF and i != k:
                d[i] = [x if x <= a + y else a + y for x, y in zip(di, dk)]
    q = data[p]
    p += 1
    for i in range(p, p + 2 * q, 2):
        x = d[data[i] - 1][data[i + 1] - 1]
        print(x if x < INF else -1)


main()
