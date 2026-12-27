# HackerRank: Queens on Board

M = 10**9 + 7
cache = {}

def subsets(m, free):
    # queen sets of one row where a blocked cell separates neighbours
    res = []
    for q in range(1 << m):
        if q & ~free:
            continue
        ok = True
        seen = False
        for i in range(m):
            if not free >> i & 1:
                seen = False
            elif q >> i & 1:
                if seen:
                    ok = False
                    break
                seen = True
        if ok:
            res.append(q)
    return res

sub = {(m, f): subsets(m, f) for m in range(1, 6) for f in range(1 << m)}

def step(m, free, st):
    key = (m, free, st)
    if key not in cache:
        full = (1 << m) - 1
        v, l, r = st
        att = v | l | r
        out = []
        for q in sub[m, free]:
            if not q & att:
                out.append(((v & free) | q, ((l & free | q) << 1) & full, (r & free | q) >> 1))
        cache[key] = out
    return cache[key]

for _ in range(int(input())):
    n, m = map(int, input().split())
    d = {(0, 0, 0): 1}
    for _ in range(n):
        s = input().strip()
        free = sum(1 << i for i in range(m) if s[i] == '.')
        e = {}
        for st, w in d.items():
            for x in step(m, free, st):
                e[x] = e.get(x, 0) + w
        d = {k: w % M for k, w in e.items()}
    print((sum(d.values()) - 1) % M)
