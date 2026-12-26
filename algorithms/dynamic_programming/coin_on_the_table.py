# HackerRank: Coin on the Table

n, m, k = map(int, input().split())
g = [input().strip() for _ in range(n)]
I = 10**9
D = ((-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R'))
best = [[I] * m for _ in range(n)]  # fewest changes to stand here so far
best[0][0] = 0
cur = {(0, 0): 0}
res = I
# layer t: cells reached at time t with fewer changes than at any earlier time
for t in range(k + 1):
    nxt = {}
    for (i, j), c in cur.items():
        if g[i][j] == '*':
            res = min(res, c)
            continue
        for dx, dy, ch in D:
            x = i + dx
            y = j + dy
            if 0 <= x < n and 0 <= y < m:
                w = c + (g[i][j] != ch)
                if w < best[x][y] and w < nxt.get((x, y), I):
                    nxt[x, y] = w
    for (x, y), w in nxt.items():
        best[x][y] = w
    cur = nxt
print(-1 if res == I else res)
