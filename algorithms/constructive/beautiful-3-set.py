# HackerRank: Beautiful 3 Set
n = int(input())
k = (n + 1) // 3
t = [(i, 2 * k - 2 * i, k + i) for i in range(k + 1)]
t += [(k + 1 + i, 2 * k - 1 - 2 * i, i) for i in range(k)]
d = n - 3 * k
t = [(x + d, y, z) for x, y, z in t if x + d >= 0]
print(len(t))
for r in t:
    print(*r)
