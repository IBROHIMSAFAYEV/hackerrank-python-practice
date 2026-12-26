# HackerRank: Array and Queries

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]
    A = D[1:n+1]
    q = D[n+1]
    c = {}
    for x in A:
        c[x] = c.get(x, 0)+1
    g = c.get
    f = 0
    for x in c:
        d = c[x]-g(x-1, 0)
        if d > 0:
            f += d
    res = 0
    p = n+2
    for i in range(1, q+1):
        k = D[p]-1
        v = D[p+1]
        p += 2
        o = A[k]
        if o != v:
            A[k] = v
            co = g(o, 0)
            if co > g(o-1, 0):
                f -= 1
            if g(o+1, 0) >= co:
                f += 1
            c[o] = co-1
            cv = g(v, 0)
            if cv >= g(v-1, 0):
                f += 1
            if g(v+1, 0) > cv:
                f -= 1
            c[v] = cv+1
        res += i*f
    print(res % (10**9+7))
main()
