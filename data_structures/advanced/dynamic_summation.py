# HackerRank: Dynamic Summation

import sys
from bisect import bisect_right
from math import gcd
def main():
    D = sys.stdin.buffer.read().split()
    n = int(D[0])
    L = 1
    for i in range(2, 102):
        L = L*i//gcd(L, i)
    adj = [[] for _ in range(n+1)]
    p = 1
    for _ in range(n-1):
        x = int(D[p]); y = int(D[p+1]); p += 2
        adj[x].append(y); adj[y].append(x)
    par = [0]*(n+1); order = [1]
    for u in order:
        for v in adj[u]:
            if v != par[u]:
                par[v] = u; order.append(v)
    sz = [1]*(n+1)
    for u in reversed(order):
        sz[par[u]] += sz[u]
    tin = [0]*(n+1); nxt = [0]*(n+1); nxt[0] = 1
    ch = [[] for _ in range(n+1)]
    for u in order:
        q = par[u]
        tin[u] = nxt[q]; nxt[q] += sz[u]; nxt[u] = tin[u]+1
        ch[q].append(tin[u])
    at = [0]*(n+2)
    for u in order:
        at[tin[u]] = u
    b1 = [0]*(n+2); b2 = [0]*(n+2)
    def upd(l, r, w):
        i = l; z = w*(l-1)
        while i <= n:
            b1[i] += w; b2[i] += z; i += i & -i
        i = r+1; z = w*r
        while i <= n:
            b1[i] -= w; b2[i] -= z; i += i & -i
    def pre(k):
        i = k; s = t = 0
        while i:
            s += b1[i]; t += b2[i]; i &= i-1
        return s*k-t
    allv = 0
    out = []
    Q = int(D[p]); p += 1
    for _ in range(Q):
        c = D[p]; r = int(D[p+1]); t = int(D[p+2])
        whole = False
        if r == t:
            whole = True; lo = 1; hi = 0
        else:
            lo = tin[t]; hi = lo+sz[t]-1
            if lo <= tin[r] <= hi:
                whole = True
                h = ch[t]
                x = at[h[bisect_right(h, tin[r])-1]]
                lo = tin[x]; hi = lo+sz[x]-1
        if c == b'U':
            a = int(D[p+3]); b = int(D[p+4]); p += 5
            w = (pow(a, b, L)+pow(a+1, b, L)+pow(b+1, a, L)) % L
            if whole:
                allv += w
                if lo <= hi:
                    upd(lo, hi, -w)
            else:
                upd(lo, hi, w)
        else:
            m = int(D[p+3]); p += 4
            s = 0
            if lo <= hi:
                s = pre(hi)-pre(lo-1)+allv*(hi-lo+1)
            if whole:
                s = pre(n)+allv*n-s
            out.append(s % m)
    print('\n'.join(map(str, out)))
main()
