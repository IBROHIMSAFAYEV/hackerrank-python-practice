# HackerRank: Markov's Snakes And Ladders
# https://www.hackerrank.com/challenges/markov-snakes-and-ladders/problem

import sys
L = [l.strip() for l in sys.stdin.read().split("\n")]
t = int(L[0])
for c in range(t):
    pr = [float(v) for v in L[4 * c + 1].split(",")]
    jump = {}
    for ln in (L[4 * c + 3], L[4 * c + 4]):
        for pair in ln.split():
            a, b = pair.split(",")
            jump[int(a)] = int(b)
    tr = [None] * 101
    for s in range(1, 100):
        tr[s] = [(jump.get(s + k + 1, s + k + 1) if s + k + 1 <= 100 else s, q) for k, q in enumerate(pr)]
    dist = [0.0] * 101
    dist[1] = 1.0
    done = exp = 0.0
    # games longer than 1000 rolls are ignored
    for step in range(1, 1001):
        nd = [0.0] * 101
        for s in range(1, 100):
            v = dist[s]
            if v:
                for to, q in tr[s]:
                    nd[to] += v * q
        done += nd[100]
        exp += step * nd[100]
        nd[100] = 0.0
        dist = nd
        if done > 1 - 1e-7:
            break
    print(int(round(exp / done)) if done else 1000)
