# HackerRank: Company Retreat

import sys
from bisect import bisect_left
from collections import deque
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]; m = D[1]
    MOD = 10**9+7
    par = [0, 0]+D[2:n+1]
    ch = [[] for _ in range(n+1)]
    for i in range(2, n+1):
        ch[par[i]].append(i)
    order = [1]
    dep = [0]*(n+1)
    for u in order:
        for v in ch[u]:
            dep[v] = dep[u]+1
            order.append(v)
    INF = 1 << 60
    sz = [1]*(n+1); sz[0] = 0
    heavy = [0]*(n+1)
    h = [INF]*(n+1)
    leaves = 0
    for u in reversed(order):
        if h[u] == INF:
            h[u] = 1; leaves += 1
        q = par[u]
        sz[q] += sz[u]
        if h[u]+1 < h[q]:
            h[q] = h[u]+1
        if heavy[q] == 0 or sz[u] > sz[heavy[q]]:
            heavy[q] = u
    tin = [0]*(n+1); top = [0]*(n+1); at = [0]*(n+2)
    for u in order:
        if u == 1:
            tin[u] = 1; top[u] = 1
        t = tin[u]
        at[t] = u
        c = t+1
        hv = heavy[u]
        if hv:
            tin[hv] = c; top[hv] = top[u]; c += sz[hv]
            for v in ch[u]:
                if v != hv:
                    tin[v] = c; top[v] = v; c += sz[v]
    mh = max(h[1:])
    B = [[] for _ in range(mh+2)]
    for u in reversed(order):
        B[h[u]].append(u)
    need = set()
    p = n+1
    days = []
    for _ in range(m):
        d = D[p]; k = D[p+1]; p += 2
        days.append((d, k)); need.add(k if k < mh else mh)
    f = {}
    rev = order[::-1]
    mark = [0]*(n+1)
    for k in need:
        if k >= mh:
            f[k] = leaves
            continue
        if k == 1:
            f[k] = n
            continue
        if k <= 12:
            ln = [k]*(n+1)
            cnt = 0
            for u in rev:
                x = ln[u]+1
                if x > k:
                    x = 1
                    cnt += 1
                q = par[u]
                if x < ln[q]:
                    ln[q] = x
            f[k] = cnt
            continue
        W = 0
        init = B[k+1]
        i = 0; li = len(init)
        dq = deque()
        lst = []
        while i < li or dq:
            if not dq or (i < li and dep[init[i]] >= dep[dq[0]]):
                u = init[i]; i += 1
            else:
                u = dq.popleft()
            if mark[u] == k:
                continue
            mark[u] = k
            t = tin[u]
            a = bisect_left(lst, t)
            e = t+sz[u]
            lim = dep[u]+k
            b = a; ok = True; ll = len(lst)
            while b < ll and lst[b] < e:
                if dep[at[lst[b]]] < lim:
                    ok = False
                    break
                b += 1
            if not ok:
                continue
            lst[a:b] = [t]
            W += 1
            r = k
            v = u
            while v:
                tp = top[v]
                g = tin[v]-tin[tp]
                if g >= r:
                    v = at[tin[v]-r]
                    break
                r -= g+1
                v = par[tp]
            if v and h[v] > k:
                dq.append(v)
        f[k] = leaves+W
    ans = 0
    for d, k in days:
        ans += d*f[k if k < mh else mh]
    print(ans % MOD)
main()
