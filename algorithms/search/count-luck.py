# HackerRank: Count Luck

def waves(g, n, m):
    for i in range(n):
        for j in range(m):
            if g[i][j] == 'M':
                start = (i, j)
    seen = {start}
    stack = [(start, 0)]
    while stack:
        (i, j), w = stack.pop()
        if g[i][j] == '*':
            return w
        nxt = []
        for u, v in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= u < n and 0 <= v < m and g[u][v] != 'X' and (u, v) not in seen:
                seen.add((u, v))
                nxt.append((u, v))
        if len(nxt) > 1:
            w += 1
        for c in nxt:
            stack.append((c, w))

for _ in range(int(input())):
    n, m = map(int, input().split())
    g = [input().strip() for _ in range(n)]
    k = int(input())
    print('Impressed' if waves(g, n, m) == k else 'Oops!')
