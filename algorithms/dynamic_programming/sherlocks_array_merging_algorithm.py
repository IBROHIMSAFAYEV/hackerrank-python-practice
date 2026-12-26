# HackerRank: Sherlock's Array Merging Algorithm

M = 10**9 + 7
n = int(input())
a = list(map(int, input().split()))
f = [1] * (n + 1)
for i in range(1, n + 1):
    f[i] = f[i - 1] * i % M
g = [pow(x, M - 2, M) for x in f]
B = 10

def pack(v):
    return int.from_bytes(b''.join(x.to_bytes(B, 'little') for x in v), 'little')

G = pack(g)
rl = [1] * n
for i in range(n - 2, -1, -1):
    if a[i] < a[i + 1]:
        rl[i] = rl[i + 1] + 1
# d[j][p]: ways for the first j elements where the last block has p elements
d = [[0] * (n + 1) for _ in range(n + 1)]
for j in range(1, rl[0] + 1):
    d[j][j] = 1
for j in range(1, n):
    row = d[j]
    m = min(rl[j], j)
    if m == 1:
        s = 0
        for p in range(1, j + 1):
            s += row[p] * p
        d[j + 1][1] = (d[j + 1][1] + s) % M
        continue
    v = [row[p] * f[p] % M for p in range(j, -1, -1)]
    c = (pack(v) * G).to_bytes((n + j + 4) * B, 'little')
    for l in range(1, m + 1):
        t = (j - l) * B
        d[j + l][l] = int.from_bytes(c[t:t + B], 'little') % M
print(sum(d[n]) % M)
