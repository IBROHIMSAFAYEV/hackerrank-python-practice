# HackerRank: Xor-sequence

import os
def X(n):
    return [n, 1, n + 1, 0][n % 4]
def G(x):
    return 2 * X(x // 2) ^ ((x + 1) // 2 & 1 if x % 2 else 0)
out = open(os.environ['OUTPUT_PATH'], 'w')
for _ in range(int(input())):
    l, r = map(int, input().split())
    print(G(r) ^ G(l - 1), file=out)
