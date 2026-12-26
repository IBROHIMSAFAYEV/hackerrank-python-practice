# HackerRank: The Strange Function

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from math import gcd
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    A = d[1:n+1]
    N = 1
    while N < n + 2:
        N *= 2
    INF = 1 << 60
    # leaf l (shifted by 1): prefix sum before l + max(l..r); minimise it
    V = [INF] * (2 * N)
    T = [0] * (2 * N)
    s = 0
    for i in range(n):
        V[N + 1 + i] = s
        s += A[i]
    for i in range(N - 1, 0, -1):
        V[i] = min(V[2*i], V[2*i+1])
    def add(i, j, v):
        l = N + i; r = N + j + 2
        while l ^ r ^ 1:
            if not l & 1:
                V[l+1] += v; T[l+1] += v
            if r & 1:
                V[r-1] += v; T[r-1] += v
            l >>= 1; r >>= 1
            x = V[2*l]; y = V[2*l+1]
            V[l] = (x if x < y else y) + T[l]
            x = V[2*r]; y = V[2*r+1]
            V[r] = (x if x < y else y) + T[r]
        l >>= 1
        while l:
            x = V[2*l]; y = V[2*l+1]
            V[l] = (x if x < y else y) + T[l]
            l >>= 1
    def query(i, j):
        l = N + i; r = N + j + 2
        a = b = INF
        while l ^ r ^ 1:
            if not l & 1 and V[l+1] < a:
                a = V[l+1]
            if r & 1 and V[r-1] < b:
                b = V[r-1]
            l >>= 1; r >>= 1
            a += T[l]; b += T[r]
        if b < a:
            a = b
        l >>= 1
        while l:
            a += T[l]
            l >>= 1
        return a
    st = []
    G = []   # [gcd, last left end]
    s = 0
    best = 0
    for r in range(n):
        a = A[r]
        s += a
        e = r
        add(r, r, a)
        while st and st[-1][1] <= a:
            p, v = st.pop()
            if v != a:
                add(p, e - 1, a - v)
            e = p
        st.append((e, a))
        new = []
        pg = -1
        for g, h in G:
            g = gcd(g, a)
            if g == pg:
                new[-1][1] = h
            else:
                new.append([g, h]); pg = g
        g = abs(a)
        if g == pg:
            new[-1][1] = r
        else:
            new.append([g, r])
        G = new
        lo = 0
        for g, h in G:
            if g:
                v = g * (s - query(lo, h))
                if v > best:
                    best = v
            lo = h + 1
    OUT(best)
main()
