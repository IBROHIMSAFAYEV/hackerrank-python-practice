# HackerRank: Snakes and Ladders: The Quickest Way Up

import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    p = 1
    for _ in range(data[0]):
        jump = list(range(101))
        for _ in range(2):
            c = data[p]
            p += 1
            for _ in range(c):
                jump[data[p]] = data[p + 1]
                p += 2
        dist = [-1] * 101
        dist[1] = 0
        order = [1]
        for u in order:
            for v in range(u + 1, min(u + 6, 100) + 1):
                w = jump[v]
                if dist[w] < 0:
                    dist[w] = dist[u] + 1
                    order.append(w)
        print(dist[100])


main()
