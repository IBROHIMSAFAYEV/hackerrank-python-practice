# HackerRank: Cut the Tree

import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
s = [0] + data[1:n + 1]
total = sum(s)
adj = [[] for _ in range(n + 1)]
for i in range(n + 1, n + 1 + 2 * (n - 1), 2):
    a, b = data[i], data[i + 1]
    adj[a].append(b)
    adj[b].append(a)
parent = [0] * (n + 1)
order = [1]
for u in order:
    for v in adj[u]:
        if v != parent[u]:
            parent[v] = u
            order.append(v)
best = float('inf')
for u in reversed(order[1:]):
    best = min(best, abs(total - 2 * s[u]))
    s[parent[u]] += s[u]
print(best)
