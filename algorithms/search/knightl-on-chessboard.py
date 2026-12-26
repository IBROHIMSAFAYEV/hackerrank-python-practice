# HackerRank: KnightL on a Chessboard

n = int(input())

def bfs(a, b):
    dist = [[-1] * n for _ in range(n)]
    dist[0][0] = 0
    queue = [(0, 0)]
    moves = {(p * s, q * t) for p, q in ((a, b), (b, a)) for s in (1, -1) for t in (1, -1)}
    for x, y in queue:
        for dx, dy in moves:
            u, v = x + dx, y + dy
            if 0 <= u < n and 0 <= v < n and dist[u][v] < 0:
                dist[u][v] = dist[x][y] + 1
                queue.append((u, v))
    return dist[n - 1][n - 1]

res = [[0] * n for _ in range(n)]
for i in range(1, n):
    for j in range(i, n):
        res[i][j] = res[j][i] = bfs(i, j)
for i in range(1, n):
    print(*res[i][1:])
