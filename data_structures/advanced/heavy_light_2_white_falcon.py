# HackerRank: Heavy Light 2 White Falcon

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]; Q = D[1]
    P = 10**9+7
    adj = [[] for _ in range(n+1)]
    p = 2
    for _ in range(n-1):
        x = D[p]+1; y = D[p+1]+1; p += 2
        adj[x].append(y); adj[y].append(x)
    par = [0]*(n+1); dep = [0]*(n+1); order = [1]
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
    top = [0]*(n+1); tin = [0]*(n+1)
    top[1] = 1; tin[1] = 1
    for u in order:
        h = heavy[u]
        if h:
            c = tin[u]+1
            tin[h] = c; top[h] = top[u]; c += sz[h]
            for v in adj[u]:
                if v != h and v != par[u]:
                    tin[v] = c; top[v] = v; c += sz[v]
    bit = [0]*(n+2)
    MASK = (1 << 64)-1
    inv2 = (P+1)//2
    def add(l, r, s, d):
        a = s-l*d
        c2 = d % P
        c1 = (2*a+d) % P
        i = l
        w = (c2 << 128) | (c1 << 64) | ((-2*a*(i-1)-d*i*(i-1)) % P)
        while i <= n:
            bit[i] += w; i += i & -i
        i = r+1
        w = ((P-c2) << 128) | ((P-c1) << 64) | ((2*a*(i-1)+d*i*(i-1)) % P)
        while i <= n:
            bit[i] += w; i += i & -i
    def pre(x):
        i = x; s = 0
        while i:
            s += bit[i]; i &= i-1
        return (s >> 128)*x % P*x+((s >> 64) & MASK)*x+(s & MASK)
    out = []
    for _ in range(Q):
        x = D[p+1]+1; y = D[p+2]+1
        if D[p] == 1:
            k = D[p+3]; p += 4
            a = x; b = y
            while top[a] != top[b]:
                if dep[top[a]] >= dep[top[b]]:
                    a = par[top[a]]
                else:
                    b = par[top[b]]
            l = a if dep[a] < dep[b] else b
            dx = dep[x]+1
            dl = dx-2*dep[l]
            tl = top[l]
            u = x
            while top[u] != tl:
                t = top[u]
                add(tin[t], tin[u], (dx-dep[t])*k, -k)
                u = par[t]
            add(tin[l], tin[u], (dx-dep[l])*k, -k)
            u = y
            while top[u] != tl:
                t = top[u]
                add(tin[t], tin[u], (dl+dep[t])*k, k)
                u = par[t]
            if u != l:
                add(tin[l]+1, tin[u], (dl+dep[l]+1)*k, k)
        else:
            p += 3
            s = 0
            while top[x] != top[y]:
                if dep[top[x]] < dep[top[y]]:
                    x, y = y, x
                t = top[x]
                s += pre(tin[x])-pre(tin[t]-1)
                x = par[t]
            if dep[x] > dep[y]:
                x, y = y, x
            s += pre(tin[y])-pre(tin[x]-1)
            out.append(s*inv2 % P)
    print('\n'.join(map(str, out)))
main()
