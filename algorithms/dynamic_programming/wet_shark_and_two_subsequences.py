# HackerRank: Wet Shark and Two Subsequences

M = 10**9 + 7
m, r, s = map(int, input().split())
X = list(map(int, input().split()))
if (r + s) % 2 or s > r:
    print(0)
else:
    a = (r + s) // 2
    b = (r - s) // 2
    # d[k][v]: subsequences of size k with sum v
    d = [[0] * (a + 1) for _ in range(m + 1)]
    d[0][0] = 1
    for i, x in enumerate(X):
        for k in range(i, -1, -1):
            q = d[k + 1]
            q[x:] = [(u + w) % M for u, w in zip(q[x:], d[k])]
    print(sum(d[k][a] * d[k][b] for k in range(1, m + 1)) % M)
