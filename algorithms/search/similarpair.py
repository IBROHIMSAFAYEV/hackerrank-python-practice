# HackerRank: Similar Pair

import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n, k = data[0], data[1]
children = [[] for _ in range(n + 1)]
child = [False] * (n + 1)
for i in range(2, 2 * n, 2):
    children[data[i]].append(data[i + 1])
    child[data[i + 1]] = True
root = next(v for v in range(1, n + 1) if not child[v])
tree = [0] * (n + 1)

def add(i, v):
    while i <= n:
        tree[i] += v
        i += i & -i

def query(i):
    s = 0
    while i > 0:
        s += tree[i]
        i &= i - 1
    return s

ans = 0
stack = [root]
while stack:
    u = stack.pop()
    if u < 0:
        add(-u, -1)
        continue
    ans += query(min(n, u + k)) - query(max(0, u - k - 1))
    if children[u]:
        add(u, 1)
        stack.append(-u)
        stack.extend(children[u])
print(ans)
