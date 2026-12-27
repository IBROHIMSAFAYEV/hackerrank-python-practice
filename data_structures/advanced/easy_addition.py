# HackerRank: Easy Addition

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]; R = D[1]
    P = 10**9+7
    adj = [[] for _ in range(n+1)]
    p = 2
    for _ in range(n-1):
        x = D[p]; y = D[p+1]; p += 2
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
    top = [0]*(n+1)
    for u in order:
        q = par[u]
        top[u] = top[q] if q and heavy[q] == u else u
    def lca(x, y):
        while top[x] != top[y]:
            if dep[top[x]] >= dep[top[y]]:
                x = par[top[x]]
            else:
                y = par[top[y]]
        return x if dep[x] < dep[y] else y
    pw = [1]*(n+1); iw = [1]*(n+1)
    ri = pow(R, P-2, P)
    for i in range(1, n+1):
        pw[i] = pw[i-1]*R % P
        iw[i] = iw[i-1]*ri % P
    u0 = [0]*(n+1); u1 = [0]*(n+1); u2 = [0]*(n+1)
    v0 = [0]*(n+1); v1 = [0]*(n+1); v2 = [0]*(n+1)
    U = D[p]; Q = D[p+1]; p += 2
    for _ in range(U):
        a1, d1, a2, d2, A, B = D[p:p+6]; p += 6
        l = lca(A, B)
        da = dep[A]
        w = pw[da]
        p1 = a1+da*d1; p2 = a2+da*d2
        c0 = p1*p2 % P*w % P
        c1 = -(p1*d2+p2*d1) % P*w % P
        c2 = d1*d2 % P*w % P
        u0[A] += c0; u1[A] += c1; u2[A] += c2
        q = par[l]
        u0[q] -= c0; u1[q] -= c1; u2[q] -= c2
        if B != l:
            s = da-2*dep[l]
            w = pw[s] if s >= 0 else iw[-s]
            p1 = a1+s*d1; p2 = a2+s*d2
            c0 = p1*p2 % P*w % P
            c1 = (p1*d2+p2*d1) % P*w % P
            c2 = d1*d2 % P*w % P
            v0[B] += c0; v1[B] += c1; v2[B] += c2
            v0[l] -= c0; v1[l] -= c1; v2[l] -= c2
    for u in reversed(order):
        q = par[u]
        u0[q] += u0[u]; u1[q] += u1[u]; u2[q] += u2[u]
        v0[q] += v0[u]; v1[q] += v1[u]; v2[q] += v2[u]
    S = [0]*(n+1)
    for u in order:
        x = dep[u]
        S[u] = (S[par[u]]+(u0[u]+x*(u1[u]+x*u2[u])) % P*iw[x]+(v0[u]+x*(v1[u]+x*v2[u])) % P*pw[x]) % P
    out = []
    for _ in range(Q):
        a = D[p]; b = D[p+1]; p += 2
        l = lca(a, b)
        out.append((S[a]+S[b]-S[l]-S[par[l]]) % P)
    print('\n'.join(map(str, out)))
main()
