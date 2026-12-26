# HackerRank: Grid Walking

M = 10**9 + 7
F = [1] * 301
for i in range(1, 301):
    F[i] = F[i - 1] * i % M
G = [pow(x, M - 2, M) for x in F]
for _ in range(int(input())):
    n, m = map(int, input().split())
    X = list(map(int, input().split()))
    D = list(map(int, input().split()))
    # f[s]: number of s-step walks divided by s!
    f = [1] + [0] * m
    for x, d in zip(X, D):
        p = [0] * (d + 2)
        p[x] = 1
        w = []
        for s in range(m + 1):
            w.append(sum(p) % M * G[s] % M)
            p = [0] + [(u + v) % M for u, v in zip(p, p[2:])] + [0]
        r = w[::-1]
        f = [sum(u * v for u, v in zip(f, r[m - s:])) % M for s in range(m + 1)]
    print(f[m] * F[m] % M)
