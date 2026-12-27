# HackerRank: Coprime Paths

import sys
from collections import Counter


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]
    primes = [p for p in range(2, 3163)
              if all(p % d for d in range(2, int(p ** 0.5) + 1))]
    # squarefree divisors > 1 of every value, split by Moebius sign
    odd, even = [()], [()]
    known = {}
    for x in data[2:2 + n]:
        if x not in known:
            y, ps = x, []
            for p in primes:
                if p * p > y:
                    break
                if y % p == 0:
                    ps.append(p)
                    while y % p == 0:
                        y //= p
            if y > 1:
                ps.append(y)
            minus = list(ps)
            plus = [a * b for i, a in enumerate(ps) for b in ps[:i]]
            if len(ps) == 3:
                minus.append(ps[0] * ps[1] * ps[2])
            known[x] = (minus, plus)
        a, b = known[x]
        odd.append(a)
        even.append(b)
    # a divisor owned by a single vertex never matters
    freq = Counter(d for s in odd for d in s)
    freq.update(d for s in even for d in s)
    ids = {d: i for i, d in enumerate(d for d in freq if freq[d] > 1)}
    odd = [[ids[d] for d in s if d in ids] for s in odd]
    even = [[ids[d] for d in s if d in ids] for s in even]

    adj = [[] for _ in range(n + 1)]
    p = 2 + n
    for i in range(p, p + 2 * (n - 1), 2):
        u, v = data[i], data[i + 1]
        adj[u].append(v)
        adj[v].append(u)
    p += 2 * (n - 1)
    parent = [0] * (n + 1)
    depth = [0] * (n + 1)
    tin = [0] * (n + 1)
    tout = [0] * (n + 1)
    tour = []
    stack = [1]
    while stack:
        u = stack.pop()
        if u < 0:
            tout[-u] = len(tour)
            tour.append(-u)
            continue
        tin[u] = len(tour)
        tour.append(u)
        stack.append(-u)
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append(v)
    # heavy chains give fast lowest common ancestors
    size = [1] * (n + 1)
    order = [u for i, u in enumerate(tour) if tin[u] == i]
    for u in reversed(order):
        size[parent[u]] += size[u]
    head = list(range(n + 1))
    for u in order:
        kids = [v for v in adj[u] if v != parent[u]]
        if kids:
            head[max(kids, key=size.__getitem__)] = head[u]
    qs = []
    walks = []
    length = 0
    B = max(1, int(2 * n / max(1, q) ** 0.5 * 1.2))
    for i in range(q):
        u, v = data[p + 2 * i], data[p + 2 * i + 1]
        if tin[u] > tin[v]:
            u, v = v, u
        a, b = u, v
        while head[a] != head[b]:
            if depth[head[a]] >= depth[head[b]]:
                a = parent[head[a]]
            else:
                b = parent[head[b]]
        w = a if depth[a] < depth[b] else b
        walks.append((u, v, w))
        length += depth[u] + depth[v] - 2 * depth[w]
        if w == u:
            l, w = tin[u], 0
        else:
            l = tout[u]
        r = tin[v]
        k = l // B
        qs.append((k, -r if k & 1 else r, l, r, w, i))
    cnt = [0] * len(ids)
    if length < 6000000:
        # short paths: simply walk them
        for u, v, w in walks:
            path = [w]
            while u != w:
                path.append(u)
                u = parent[u]
            while v != w:
                path.append(v)
                v = parent[v]
            bad = 0
            for v in path:
                for d in odd[v]:
                    c = cnt[d]
                    bad += c
                    cnt[d] = c + 1
                for d in even[v]:
                    c = cnt[d]
                    bad -= c
                    cnt[d] = c + 1
            for v in path:
                for d in odd[v]:
                    cnt[d] = 0
                for d in even[v]:
                    cnt[d] = 0
            print(len(path) * (len(path) - 1) // 2 - bad)
        return
    qs.sort()
    on = [False] * (n + 1)
    ans = [0] * q
    # bad = number of pairs with a common prime, total = vertices on
    bad = total = 0
    L, Rr = 0, 0      # current half-open window of the tour
    for _, _, l, r, w, i in qs:
        r += 1
        todo = []
        if l < L:
            todo += tour[l:L]
        if r > Rr:
            todo += tour[Rr:r]
        if l > L:
            todo += tour[L:l]
        if r < Rr:
            todo += tour[r:Rr]
        L, Rr = l, r
        for v in todo:
            if on[v]:
                on[v] = False
                total -= 1
                for d in odd[v]:
                    c = cnt[d] = cnt[d] - 1
                    bad -= c
                for d in even[v]:
                    c = cnt[d] = cnt[d] - 1
                    bad += c
            else:
                on[v] = True
                total += 1
                for d in odd[v]:
                    c = cnt[d]
                    bad += c
                    cnt[d] = c + 1
                for d in even[v]:
                    c = cnt[d]
                    bad -= c
                    cnt[d] = c + 1
        if w:
            extra = sum([cnt[d] for d in odd[w]]) - sum([cnt[d] for d in even[w]])
            ans[i] = total * (total + 1) // 2 - bad - extra
        else:
            ans[i] = total * (total - 1) // 2 - bad
    print('\n'.join(map(str, ans)))


main()
