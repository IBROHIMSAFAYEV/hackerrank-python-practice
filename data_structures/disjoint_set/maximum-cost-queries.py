# HackerRank: Super Maximum Cost Queries
import os, sys
from bisect import bisect_left, bisect_right
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
n, q = data[:2]
end = 2 + 3 * (n - 1)
edges = sorted(zip(data[4:end:3], data[2:end:3], data[3:end:3]))
parent = list(range(n + 1))
size = [1] * (n + 1)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

weights = []
prefix = [0]
for w, a, b in edges:
    a = find(a)
    b = find(b)
    weights.append(w)
    prefix.append(prefix[-1] + size[a] * size[b])
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
res = []
for i in range(end, end + 2 * q, 2):
    lo, hi = data[i], data[i + 1]
    res.append(prefix[bisect_right(weights, hi)] - prefix[bisect_left(weights, lo)])
print(*res, sep=chr(10), file=F)
F.flush()
