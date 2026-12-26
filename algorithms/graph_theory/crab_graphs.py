# HackerRank: Crab Graphs

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        n, t, m = data[p], data[p + 1], data[p + 2]
        p += 3
        adj = [[] for _ in range(n + 1)]
        for _ in range(m):
            u, v = data[p], data[p + 1]
            p += 2
            adj[u].append(v)
            adj[v].append(u)
        # Assign feet to heads: each head takes up to t feet, each
        # vertex is a foot at most once (max flow with unit augmentation).
        feet = [set() for _ in range(n + 1)]
        head = [0] * (n + 1)
        total = 0
        for start in range(1, n + 1):
            # find a head with spare room for foot 'start'
            prev = {}
            queue = [start]
            done = 0
            for f in queue:
                for h in adj[f]:
                    if h in prev:
                        continue
                    prev[h] = f
                    if len(feet[h]) < t:
                        done = h
                        break
                    queue.extend(feet[h])
                if done:
                    break
            if done:
                total += 1
                h = done
                while True:
                    f = prev[h]
                    old = head[f]
                    if old:
                        feet[old].discard(f)
                    head[f] = h
                    feet[h].add(f)
                    if f == start:
                        break
                    h = old
        print(total)


main()
