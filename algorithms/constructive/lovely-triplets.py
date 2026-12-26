# HackerRank: Lovely Triplets
P, Q = map(int, input().split())
items = {}
if Q == 2:
    for a in range(3, 100):
        v = a * (a - 1) * (a - 2) // 6
        if v <= P:
            items[v] = (a + 1, a, 0, 0)
else:
    o = 3 * ((Q - 1) // 2) if Q % 2 else 1 + 3 * ((Q - 2) // 2)
    for a in range(1, 99):
        for b in range(a, 99):
            for c in range(b, 99 - a - b):
                v = a * b * c
                if v > P:
                    break
                k = a + b + c + o
                if k <= 100 and (v not in items or items[v][0] > k):
                    items[v] = (k, a, b, c)
best = [0] + [9999] * P
frm = [0] * (P + 1)
for v, t in items.items():
    k = t[0]
    for p in range(v, P + 1):
        if best[p - v] + k < best[p]:
            best[p] = best[p - v] + k
            frm[p] = v
n = 0
edges = []
p = P
while p:
    v = frm[p]
    t = items[v]
    p -= v
    if Q == 2:
        n += 1
        hub = n
        for _ in range(t[1]):
            n += 1
            edges.append((hub, n))
        continue
    if Q % 2:
        ends = [n + 1, n + 2, n + 3]
        n += 3
        edges += [(ends[0], ends[1]), (ends[1], ends[2]), (ends[0], ends[2])]
        arm = (Q - 3) // 2
    else:
        n += 1
        ends = [n, n, n]
        arm = (Q - 2) // 2
    for i in range(3):
        u = ends[i]
        for _ in range(arm):
            n += 1
            edges.append((u, n))
            u = n
        for _ in range(t[i + 1]):
            n += 1
            edges.append((u, n))
print(n, len(edges))
for e in edges:
    print(*e)
