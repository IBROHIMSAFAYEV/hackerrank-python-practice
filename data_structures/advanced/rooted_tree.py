# HackerRank: Rooted Tree

import sys
def main():
    D = sys.stdin.buffer.read().split()
    n = int(D[0]); E = int(D[1]); r = int(D[2])
    P = 10**9+7
    adj = [[] for _ in range(n+1)]
    p = 3
    for _ in range(n-1):
        x = int(D[p]); y = int(D[p+1]); p += 2
        adj[x].append(y); adj[y].append(x)
    par = [0]*(n+1); dep = [0]*(n+1); order = [r]
    for u in order:
        for v in adj[u]:
            if v != par[u]:
                par[v] = u; dep[v] = dep[u]+1; order.append(v)
    sz = [1]*(n+1); heavy = [0]*(n+1); sz[0] = 0
    for u in reversed(order):
        q = par[u]
        sz[q] += sz[u]
        if heavy[q] == 0 or sz[u] > sz[heavy[q]]:
            heavy[q] = u
    top = [0]*(n+1); tin = [0]*(n+1); nxt = [0]*(n+1)
    nxt[0] = 1
    for u in order:
        q = par[u]
        tin[u] = nxt[q]; nxt[q] += sz[u]; nxt[u] = tin[u]+1
        top[u] = top[q] if q and heavy[q] == u else u
    bit = [0]*(n+2)
    MASK = (1 << 64)-1
    out = []
    inv2 = (P+1)//2
    def path(a):
        i = tin[a]; s = 0
        while i:
            s += bit[i]; i &= i-1
        x = dep[a]
        return ((s >> 128)*x % P*x+((s >> 64) & MASK)*x+(s & MASK))
    for _ in range(E):
        if D[p] == b'U':
            T = int(D[p+1]); V = int(D[p+2]); K = int(D[p+3]); p += 4
            t = dep[T]
            c2 = K % P
            c1 = (2*V+K*(1-2*t)) % P
            c0 = (2*V*(1-t)+K*(t*t-t)) % P
            w = (c2 << 128) | (c1 << 64) | c0
            i = tin[T]; e = i+sz[T]
            while i <= n:
                bit[i] += w; i += i & -i
            if e <= n:
                w = ((P-c2) << 128) | ((P-c1) << 64) | (P-c0)
                while e <= n:
                    bit[e] += w; e += e & -e
        else:
            a = int(D[p+1]); b = int(D[p+2]); p += 3
            x = a; y = b
            while top[x] != top[y]:
                if dep[top[x]] >= dep[top[y]]:
                    x = par[top[x]]
                else:
                    y = par[top[y]]
            l = x if dep[x] < dep[y] else y
            s = path(a)+path(b)-path(l)
            if par[l]:
                s -= path(par[l])
            out.append(s*inv2 % P)
    print('\n'.join(map(str, out)))
main()
