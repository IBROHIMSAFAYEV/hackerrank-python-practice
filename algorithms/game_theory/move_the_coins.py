# HackerRank: Move the Coins

import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
coins = [0] + data[1:n + 1]
p = n + 1
adj = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = data[p], data[p + 1]
    p += 2
    adj[a].append(b)
    adj[b].append(a)
par = [0] * (n + 1)
dep = [0] * (n + 1)
tin = [0] * (n + 1)
order = []
st = [1]
while st:
    v = st.pop()
    tin[v] = len(order)
    order.append(v)
    for u in adj[v]:
        if u != par[v]:
            par[u] = v
            dep[u] = dep[v] ^ 1
            st.append(u)
size = [1] * (n + 1)
x = coins[:]
total = 0
for v in reversed(order):
    if dep[v]:
        total ^= coins[v]
    size[par[v]] += size[v]
    x[par[v]] ^= x[v]
q = data[p]
p += 1
out = []
for _ in range(q):
    u, v = data[p], data[p + 1]
    p += 2
    if tin[u] <= tin[v] < tin[u] + size[u]:
        out.append('INVALID')
        continue
    r = total
    if dep[v] == dep[u]:
        r ^= x[u]
    out.append('YES' if r else 'NO')
print('\n'.join(out))
