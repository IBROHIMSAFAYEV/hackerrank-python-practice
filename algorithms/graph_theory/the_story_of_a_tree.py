# HackerRank: The Story of a Tree

import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n = data[p]
        p += 1
        adj = [[] for _ in range(n + 1)]
        for _ in range(n - 1):
            u, v = data[p], data[p + 1]
            p += 2
            adj[u].append(v)
            adj[v].append(u)
        g, k = data[p], data[p + 1]
        p += 2
        guesses = set()
        for _ in range(g):
            guesses.add((data[p], data[p + 1]))
            p += 2
        parent = [0] * (n + 1)
        order = [1]
        for u in order:
            for v in adj[u]:
                if v != parent[u]:
                    parent[v] = u
                    order.append(v)
        score = [0] * (n + 1)
        score[1] = sum(parent[v] == u for u, v in guesses)
        for v in order[1:]:
            u = parent[v]
            score[v] = score[u] - ((u, v) in guesses) + ((v, u) in guesses)
        wins = sum(score[v] >= k for v in order)
        c = gcd(wins, n)
        print('%d/%d' % (wins // c, n // c))


main()
