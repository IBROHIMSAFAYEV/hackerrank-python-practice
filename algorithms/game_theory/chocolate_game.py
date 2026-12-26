# HackerRank: Chocolate Game

from collections import Counter
n = int(input())
a = [0] + list(map(int, input().split()))
X = [0] * (n + 1)
A = [Counter(), Counter()]
B = [Counter(), Counter()]
A[0][0] = 1
lose = 0
for r in range(1, n + 1):
    X[r] = (a[r] - a[r - 1]) ^ (X[r - 2] if r > 1 else 0)
    k = r % 2
    lose += A[k][X[r]] + B[k][X[r]]
    A[k][X[r]] += 1
    B[k][X[r] ^ a[r]] += 1
print(n * (n - 1) // 2 - lose)
