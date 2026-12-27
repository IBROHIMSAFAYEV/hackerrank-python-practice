# HackerRank: Tree Flow

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    adj = [[] for _ in range(n + 1)]
    for i in range(1, 1 + 3 * (n - 1), 3):
        a, b, c = data[i], data[i + 1], data[i + 2]
        adj[a].append(b)
        adj[a].append(c)
        adj[b].append(a)
        adj[b].append(c)
    del data

    def total(s):
        dist = [-1] * (n + 1)
        dist[s] = 0
        stack = [s]
        res = 0
        while stack:
            u = stack.pop()
            du = dist[u]
            res += du
            au = adj[u]
            for j in range(0, len(au), 2):
                v = au[j]
                if dist[v] < 0:
                    dist[v] = du + au[j + 1]
                    stack.append(v)
        return res

    # Max flow 1 -> n in the complete graph; by the triangle inequality
    # the tightest cut isolates vertex 1 or vertex n.
    print(min(total(1), total(n)))


main()
