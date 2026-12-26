# HackerRank: Castle on the Grid
import os, sys
from collections import deque
F = open(os.environ['OUTPUT_PATH'],'w')
data = sys.stdin.read().split()
n = int(data[0])
g = data[1:n + 1]
a, b, c, d = map(int, data[n + 1:n + 5])
dist = {(a, b): 0}
q = deque([(a, b)])
while q:
    x, y = q.popleft()
    nd = dist[x, y] + 1
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        u, v = x + dx, y + dy
        while 0 <= u < n and 0 <= v < n and g[u][v] == '.':
            if (u, v) not in dist:
                dist[u, v] = nd
                q.append((u, v))
            u += dx
            v += dy
print(dist.get((c, d), -1), file=F)
F.flush()
