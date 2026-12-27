# HackerRank: XOR Subsequences

import os, sys
S = 1 << 16
f = [0] * S
f[0] = 1
cur = 0
data = sys.stdin.read().split()[1:]
for v in data:
    cur ^= int(v)
    f[cur] += 1
def fwht(f):
    # each pass moves index bit 0 to the top bit; 16 passes restore order
    for _ in range(16):
        u, v = f[::2], f[1::2]
        f = [x + y for x, y in zip(u, v)] + [x - y for x, y in zip(u, v)]
    return f
c = [x // S for x in fwht([x * x for x in fwht(f)])]
c[0] -= len(data) + 1
m = max(c)
print(c.index(m), m // 2, file=open(os.environ['OUTPUT_PATH'], 'w'))
