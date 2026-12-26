# HackerRank: Longest Mod Path
import sys
from math import gcd

def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    adj = [[] for _ in range(n + 1)]
    p = 1
    ed = []
    for i in range(n):
        a, b, x = d[p], d[p + 1], d[p + 2]
        p += 3
        ed.append((a, b, x))
        adj[a].append((b, x))
        adj[b].append((a, -x))
    D = [None] * (n + 1)
    D[1] = 0
    st = [1]
    while st:
        u = st.pop()
        du = D[u]
        for v, x in adj[u]:
            if D[v] is None:
                D[v] = du + x
                st.append(v)
    G = 0
    for a, b, x in ed:
        G = gcd(G, abs(D[a] + x - D[b]))
    q = d[p]
    p += 1
    out = []
    for i in range(q):
        s, e, m = d[p], d[p + 1], d[p + 2]
        p += 3
        g = gcd(G, m)
        out.append(m - g + (D[e] - D[s]) % g)
    print('\n'.join(map(str, out)))

main()
