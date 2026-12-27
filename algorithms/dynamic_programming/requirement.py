# HackerRank: Requirement

n, m = map(int, input().split())
pre = [0] * n
for _ in range(m):
    x, y = map(int, input().split())
    pre[y] |= 1 << x
N = 1 << n
# closed sets: S can be the set of variables with value <= v
ok = [1] * N
for S in range(N):
    for y in range(n):
        if S >> y & 1 and pre[y] & ~S:
            ok[S] = 0
            break
f = ok[:]
for level in range(9):
    for b in range(n):
        w = 1 << b
        for S in range(N):
            if S & w:
                f[S] += f[S ^ w]
    f = [x * o for x, o in zip(f, ok)]
print(f[N - 1] % 1007)
