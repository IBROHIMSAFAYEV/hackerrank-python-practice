# HackerRank: Maximizing the Function 

import os, sys
data = list(map(int, sys.stdin.buffer.read().split()))
n, q = data[0], data[1]
pre = [0] * (n + 2)
cur = 0
for i in range(n):
    cur ^= data[2 + i]
    pre[i + 2] = pre[i + 1] + cur
out = []
for i in range(2 + n, 2 + n + 3 * q, 3):
    x, y, k = data[i], data[i + 1], data[i + 2]
    m = y - x + 2
    if k:
        out.append((m // 2) * ((m + 1) // 2))
    else:
        c = pre[y + 2] - pre[x]
        out.append(c * (m - c))
print('\n'.join(map(str, out)), file=open(os.environ['OUTPUT_PATH'], 'w'))
