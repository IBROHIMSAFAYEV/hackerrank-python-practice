# HackerRank: Construct the Array

n, k, x = map(int, input().split())
M = 10**9 + 7
a, b = 1, 0
for _ in range(n - 1):
    a, b = b * (k - 1) % M, (a + b * (k - 2)) % M
print(a if x == 1 else b)
