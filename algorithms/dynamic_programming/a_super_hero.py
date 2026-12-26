# HackerRank: A Super Hero

import sys
from itertools import accumulate

def main():
    read = sys.stdin.buffer.readline
    TOP = 1001
    INF = 10 ** 9
    for _ in range(int(read())):
        n, m = map(int, read().split())
        power = [read() for _ in range(n)]
        ammo = [read() for _ in range(n)]
        # need[b]: extra bullets required from this level on when
        # b bullets were taken from the previous level
        need = [0] * (TOP + 1)
        for i in range(n - 1, -1, -1):
            best = [INF] * (TOP + 1)
            for p, b in zip(map(int, power[i].split()), map(int, ammo[i].split())):
                c = need[b]
                if c < best[p]:
                    best[p] = c
            free = list(accumulate(best, min))
            pay = list(accumulate([best[p] + p for p in range(TOP, -1, -1)], min))
            pay.reverse()
            need = [min(x, y - b) for b, (x, y) in enumerate(zip(free, pay))]
        print(need[0])

main()
