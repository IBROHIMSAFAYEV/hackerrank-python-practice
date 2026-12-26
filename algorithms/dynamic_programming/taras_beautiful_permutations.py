# HackerRank: Tara's Beautiful Permutations

M = 10**9 + 7
H = (M + 1) // 2
f = [1] * 2005
for i in range(1, 2005):
    f[i] = f[i - 1] * i % M
g = [pow(x, M - 2, M) for x in f]
for _ in range(int(input())):
    n = int(input())
    d = n - len(set(input().split()))
    # inclusion-exclusion over the pairs that stay adjacent
    r = 0
    for i in range(d + 1):
        t = f[d] * g[i] % M * g[d - i] % M * f[n - i] % M * pow(H, d - i, M)
        r += -t if i % 2 else t
    print(r % M)
