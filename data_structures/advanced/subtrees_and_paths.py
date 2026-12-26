# HackerRank: Subtrees And Paths

import sys
def main():
    D = sys.stdin.buffer.read().split()
    n = int(D[0])
    adj = [[] for _ in range(n+1)]
    p = 1
    for _ in range(n-1):
        x = int(D[p]); y = int(D[p+1]); p += 2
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
    N = 1
    while N < n+2:
        N *= 2
    I = -(1 << 60)
    mx = [0]*(2*N); lz = [0]*(2*N)
    Q = int(D[p]); p += 1
    out = []
    for _ in range(Q):
        if D[p] == b'add':
            t = int(D[p+1]); c = int(D[p+2]); p += 3
            l = tin[t]+N-1; r = l+sz[t]+1
            while l ^ r ^ 1:
                if not l & 1:
                    mx[l ^ 1] += c; lz[l ^ 1] += c
                if r & 1:
                    mx[r ^ 1] += c; lz[r ^ 1] += c
                l >>= 1; r >>= 1
                u = mx[2*l]; v = mx[2*l+1]
                mx[l] = (u if u > v else v)+lz[l]
                u = mx[2*r]; v = mx[2*r+1]
                mx[r] = (u if u > v else v)+lz[r]
            l >>= 1
            while l:
                u = mx[2*l]; v = mx[2*l+1]
                mx[l] = (u if u > v else v)+lz[l]
                l >>= 1
        else:
            x = int(D[p+1]); y = int(D[p+2]); p += 3
            best = I
            while True:
                tx = top[x]; ty = top[y]
                if tx == ty:
                    a = tin[x]; b = tin[y]
                    if a > b:
                        a, b = b, a
                    tx = 0
                elif dep[tx] >= dep[ty]:
                    a = tin[tx]; b = tin[x]; x = par[tx]
                else:
                    a = tin[ty]; b = tin[y]; y = par[ty]
                l = a+N-1; r = b+N+1
                a = b = I
                while l ^ r ^ 1:
                    if not l & 1 and mx[l ^ 1] > a:
                        a = mx[l ^ 1]
                    if r & 1 and mx[r ^ 1] > b:
                        b = mx[r ^ 1]
                    l >>= 1; r >>= 1
                    a += lz[l]; b += lz[r]
                if b > a:
                    a = b
                l >>= 1
                while l:
                    a += lz[l]; l >>= 1
                if a > best:
                    best = a
                if tx == 0:
                    break
            out.append(best)
    print('\n'.join(map(str, out)))
main()
