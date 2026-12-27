# HackerRank: Mr K marsh

m, n = map(int, input().split())
g = []
for _ in range(m):
    g.append(int(input().strip().replace('.', '1').replace('x', '0'), 2))
best = 0
for a in range(m):
    V = g[a]
    for b in range(a + 1, m):
        V &= g[b]
        if not V & (V - 1):
            break
        if b - a + n - 1 <= best:
            continue
        H = g[a] & g[b]
        W = V
        while W:
            l = (W & -W).bit_length() - 1
            x = H >> l
            r = (~x & (x + 1)).bit_length() - 1
            seg = (W >> l) & ((1 << r) - 1)
            w = seg.bit_length() - 1
            if w and w + b - a > best:
                best = w + b - a
            W = W >> (l + r) << (l + r)
print(2 * best if best else 'impossible')
