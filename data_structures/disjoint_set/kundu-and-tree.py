# HackerRank: Kundu and Tree
import os, sys
F = sys.stdout
data = sys.stdin.read().split()
n = int(data[0])
parent = list(range(n + 1))
size = [1] * (n + 1)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

for i in range(n - 1):
    if data[3 + 3 * i] == 'b':
        a = find(int(data[1 + 3 * i]))
        b = find(int(data[2 + 3 * i]))
        if a != b:
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]
# count triples whose vertices lie in three different black components
total = n * (n - 1) * (n - 2) // 6
for i in range(1, n + 1):
    if parent[i] == i:
        s = size[i]
        total -= s * (s - 1) * (s - 2) // 6 + s * (s - 1) // 2 * (n - s)
print(total % (10 ** 9 + 7), file=F)
F.flush()
