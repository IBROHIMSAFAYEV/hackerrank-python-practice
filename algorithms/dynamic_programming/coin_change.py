# HackerRank: The Coin Change Problem

n, m = map(int, input().split())
d = [1] + [0] * n
for c in map(int, input().split()):
    for i in range(c, n + 1):
        d[i] += d[i - c]
print(d[n])
