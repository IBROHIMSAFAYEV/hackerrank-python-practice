# HackerRank: Black and White Tree

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    g = [[] for _ in range(n + 1)]
    for i in range(2, 2 + 2 * m, 2):
        a, b = data[i], data[i + 1]
        g[a].append(b)
        g[b].append(a)
    # comps: (difference, node of the bigger side, node of the smaller side or 0)
    col = [-1] * (n + 1)
    groups = {}
    for s in range(1, n + 1):
        if col[s] >= 0:
            continue
        col[s] = 0
        q = [s]
        cnt = [1, 0]
        for v in q:
            c = 1 - col[v]
            for w in g[v]:
                if col[w] < 0:
                    col[w] = c
                    cnt[c] += 1
                    q.append(w)
        x = s
        y = g[s][0] if g[s] else 0
        if cnt[1] > cnt[0]:
            x, y = y, x
        groups.setdefault(abs(cnt[0] - cnt[1]), []).append((x, y))
    # subset sums of the differences with binary splitting of equal values
    items = []
    for d, lst in groups.items():
        if d == 0:
            continue
        k = len(lst)
        p = 1
        while k > 0:
            t = min(p, k)
            items.append((d, t))
            k -= t
            p *= 2
    total = sum(d * t for d, t in items)
    half = total // 2
    mask = (1 << (half + 1)) - 1
    bits = [1]
    for d, t in items:
        b = bits[-1]
        bits.append((b | b << (d * t)) & mask)
    t = bits[-1].bit_length() - 1
    D = total - 2 * t
    take = {}
    for i in range(len(items) - 1, -1, -1):
        if not bits[i] >> t & 1:
            d, c = items[i]
            take[d] = take.get(d, 0) + c
            t -= d * c
    # orient the components: (white node or 0, black node or 0)
    comps = []
    for d, lst in groups.items():
        k = take.get(d, 0)
        for i, (x, y) in enumerate(lst):
            comps.append((x, y) if i < k else (y, x))
    edges = []
    hub = next((c for c in comps if c[0] and c[1]), None)
    if hub is None:
        w0 = next(c for c in comps if c[0])
        b0 = next(c for c in comps if c[1])
        edges.append((w0[0], b0[1]))
        skip = {id(w0), id(b0)}
        hub = (w0[0], b0[1])
    else:
        skip = {id(hub)}
    for c in comps:
        if id(c) in skip:
            continue
        if c[0]:
            edges.append((c[0], hub[1]))
        else:
            edges.append((c[1], hub[0]))
    out = ['%d %d' % (D, len(edges))]
    out.extend('%d %d' % e for e in edges)
    print(chr(10).join(out))

main()
