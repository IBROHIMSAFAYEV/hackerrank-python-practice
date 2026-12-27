# HackerRank: Walking the Approximate Longest Path

import sys
import time
import random

def main():
    t0 = time.time()
    LIM = 7.0
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    adj = [[] for _ in range(n + 1)]
    for i in range(m):
        a = data[2 + 2 * i]
        b = data[3 + 2 * i]
        adj[a].append(b)
        adj[b].append(a)
    rnd = random.random
    best = []
    while len(best) < n and time.time() - t0 < LIM:
        t1 = time.time()
        per = 1.0 if n <= 500 else LIM
        used = [False] * (n + 1)
        free = [len(x) for x in adj]

        def grow(path):
            v = path[-1]
            while True:
                b = 0
                bd = 1e9
                for u in adj[v]:
                    if not used[u]:
                        d = free[u] + rnd() * 0.5
                        if d < bd:
                            bd = d
                            b = u
                if not b:
                    return
                used[b] = True
                path.append(b)
                for w in adj[b]:
                    free[w] -= 1
                v = b

        s = random.randint(1, n)
        used[s] = True
        for w in adj[s]:
            free[w] -= 1
        path = [s]
        grow(path)
        path.reverse()
        grow(path)
        pos = [0] * (n + 1)
        for i, v in enumerate(path):
            pos[v] = i
        it = 0
        while len(path) < n:
            it += 1
            if it & 31 == 0:
                t = time.time()
                if t - t0 > LIM or t - t1 > per:
                    break
                if rnd() < 0.3:
                    path.reverse()
                    grow(path)
                    for i, v in enumerate(path):
                        pos[v] = i
                    continue
            last = len(path) - 1
            good = []
            other = []
            for v in adj[path[-1]]:
                q = pos[v] + 1
                if q < last:
                    if free[path[q]] > 0:
                        good.append(q)
                    else:
                        other.append(q)
            if not good and not other:
                continue
            q = random.choice(good or other)
            path[q:] = path[q:][::-1]
            for i in range(q, last + 1):
                pos[path[i]] = i
            if good:
                grow(path)
                for i in range(last + 1, len(path)):
                    pos[path[i]] = i
        if len(path) > len(best):
            best = path
    print(len(best))
    print(*best)

main()
