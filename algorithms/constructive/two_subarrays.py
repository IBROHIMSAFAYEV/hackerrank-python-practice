# HackerRank: Two Subarrays

import sys

def merge(dst, src, off, cnt):
    for s in range(cnt):
        v = src[s]
        if v > dst[s + off]:
            dst[s + off] = v

def pull(dst, src, cnt):
    for s in range(cnt):
        v = src[s]
        if v > dst[s]:
            dst[s] = v

def query(G, P, par, i):
    cur = -1
    bv = -1
    bl = -1
    top = P[i + 1]
    for s in range(820, -1, -1):
        e = G[s] if s else i
        if e <= cur:
            continue
        x = cur + 1
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        val = top - P[x] - s
        if val > bv or (val == bv and x > bl):
            bv = val
            bl = x
        cur = e
    return bv, bl

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = [int(v) for v in data[1:n + 1]]
    cap = sum(set(v for v in a if v > 0))
    P = [0] * (n + 1)
    K = [0] * n
    lo = 0
    for i in range(n):
        if P[i] < lo:
            lo = P[i]
        P[i + 1] = P[i] + a[i]
        K[i] = P[i + 1] - lo
    g = max(0, max(K) - cap)
    m = n + 1
    cnt = 0
    T = [[-1] * 900 for _ in range(41)]
    G = [-1] * 900
    par = list(range(n))
    st = []
    for i in range(n):
        while st and P[st[-1]] >= P[i]:
            par[st.pop()] = i
        st.append(i)
        x = a[i]
        if x <= 0:
            continue
        lim = x * (x - 1) // 2 + 1
        tmp = [-1] * lim
        v = x - 1
        while v > 0:
            pull(tmp, T[v], v * (v + 1) // 2 + 1)
            v -= v & -v
        tmp[0] = i
        v = x
        while v <= 40:
            merge(T[v], tmp, x, lim)
            v += v & -v
        merge(G, tmp, x, lim)
        if K[i] < g:
            continue
        b, l = query(G, P, par, i)
        if b <= 0 or b < g:
            continue
        ln = i - l + 1
        if b > g or ln < m:
            g = b
            m = ln
            cnt = 1
        elif ln == m:
            cnt += 1
    if g == 0:
        cnt = n
    print(g, cnt)

main()
