# HackerRank: Insane DFS
# https://www.hackerrank.com/challenges/insane-dfs/problem

M = 10**9 + 7
n = int(input())
a = input().split()
S = 2 * n + 1000
F = [1] * S
for i in range(1, S):
    F[i] = F[i-1] * i % M
I = [1] * S
I[-1] = pow(F[-1], M-2, M)
for i in range(S-1, 0, -1):
    I[i-1] = I[i] * i % M

def C(m, k):
    if k < 0 or m < 0 or k > m:
        return 0
    return F[m] * I[k] % M * I[m-k] % M

def go(x, y, g):
    # from depth x to depth y >= 1 in g steps, each step <= +1, always >= 1
    D = g + x - y
    if D < 0 or y < 1:
        return 0
    return C(g - 1 + D, D) - C(g - 1 + D, D - x - 1)

if a[0] not in ('?', '0'):
    print(0)
else:
    r = 1
    pos = x = 0
    for i in range(1, n):
        if a[i] != '?':
            y = int(a[i])
            r = r * go(x, y, i - pos) % M
            pos, x = i, y
    r = r * go(x, 1, n - pos) % M
    print(r)
