# HackerRank: Powercode
# https://www.hackerrank.com/challenges/powercode/problem

import sys
from math import gcd
from collections import deque

def main():
    lines = sys.stdin.buffer.read().decode('latin-1').split('\n')
    lines = [l.rstrip('\r') for l in lines]
    n = int(lines[0])
    codes = lines[1:n+1]
    k = int(lines[n+1])
    words = [w.strip() for w in lines[n+2:n+2+k]]
    nxt = [{}]
    best = [0]
    for w in words:
        if not w:
            continue
        v = 0
        for ch in w:
            u = nxt[v].get(ch)
            if u is None:
                u = len(nxt)
                nxt[v][ch] = u
                nxt.append({})
                best.append(0)
            v = u
        best[v] = len(w)
    fail = [0] * len(nxt)
    q = deque(nxt[0].values())
    while q:
        v = q.popleft()
        for ch, u in nxt[v].items():
            f = fail[v]
            while f and ch not in nxt[f]:
                f = fail[f]
            f = nxt[f].get(ch, 0)
            fail[u] = f
            if best[f] > best[u]:
                best[u] = best[f]
            q.append(u)
    ps = set()
    for c in codes:
        v = 0
        d = [0] * (len(c) + 1)
        i = 0
        for ch in c:
            while v and ch not in nxt[v]:
                v = fail[v]
            v = nxt[v].get(ch, 0)
            i += 1
            b = best[v]
            if b > d[i]:
                d[i] = b
        free = 0
        reach = 0
        for i in range(len(c), 0, -1):
            if d[i] > reach:
                reach = d[i]
            if reach:
                reach -= 1
            else:
                free += 1
        ps.add(free)
    zero = 0 in ps
    ps.discard(0)
    g = 0
    for x in ps:
        g = gcd(g, x)
    if g != 1:
        print(-1)
        return
    a = min(ps)
    if a == 1:
        print(-1 if zero else 0)
        return
    INF = float('inf')
    dist = [INF] * a
    dist[0] = 0
    for x in ps:
        if x == a:
            continue
        g = gcd(a, x)
        for r in range(g):
            v = min(range(r, a, g), key=dist.__getitem__)
            cur = dist[v]
            if cur == INF:
                continue
            for _ in range(a // g):
                v = (v + x) % a
                cur += x
                if dist[v] < cur:
                    cur = dist[v]
                else:
                    dist[v] = cur
    print(max(dist) - a)

main()
