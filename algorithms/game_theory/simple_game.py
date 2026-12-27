# HackerRank: Simple Game

from operator import xor
P = 10 ** 9 + 7
n, m, k = map(int, input().split())
g = [0]
for s in range(1, n + 1):
    if k == 2:
        g.append(1 - s % 2)
    elif k > 3:
        g.append(s - 1)
    else:
        seen = set(map(xor, g[1:s], g[s - 1:0:-1]))
        for a in range(1, s // 3 + 1):
            # the other two piles are b and s - a - b with a <= b
            x = g[a]
            r = s - a
            h = r // 2
            seen |= {x ^ v for v in set(map(xor, g[a:h + 1], g[r - a:r - h - 1:-1]))}
        x = 0
        while x in seen:
            x += 1
        g.append(x)
W = 1
while W <= max(g):
    W *= 2
# polynomials are packed into integers with S bits per coefficient
S = 72
F = [0] * W
for i in range(1, n + 1):
    F[g[i]] += 1 << S * i
h = 1
while h < W:
    for i in range(0, W, 2 * h):
        for j in range(i, i + h):
            x, y = F[j], F[j + h]
            F[j], F[j + h] = x + y, x - y
    h *= 2
mask = (1 << S * (n + 1)) - 1
bias = sum(1 << S * i + S - 1 for i in range(n + 1))
zero = 0
for f in F:
    r = 1
    for c in bin(m)[2:]:
        r = r * r & mask
        if c == '1':
            r = r * f & mask
    zero += ((r + bias & mask) >> S * n) - (1 << S - 1)
total = 1
for i in range(1, m):
    total = total * (n - i) // i
print((total - zero // W) % P)
