# HackerRank: Merging Communities
import os, sys
F = sys.stdout
n, q = map(int, sys.stdin.readline().split())
parent = list(range(n + 1))
size = [1] * (n + 1)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

for _ in range(q):
    op = sys.stdin.readline().split()
    a = find(int(op[1]))
    if op[0] == 'Q':
        print(size[a], file=F)
        continue
    b = find(int(op[2]))
    if a != b:
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
F.flush()
