# HackerRank: Components in a graph
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
n = data[0]
parent = list(range(2 * n + 1))
size = [1] * (2 * n + 1)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

for i in range(n):
    a = find(data[1 + 2 * i])
    b = find(data[2 + 2 * i])
    if a != b:
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
sizes = [size[i] for i in range(1, 2 * n + 1) if parent[i] == i and size[i] > 1]
print(min(sizes), max(sizes), file=F)
F.flush()
