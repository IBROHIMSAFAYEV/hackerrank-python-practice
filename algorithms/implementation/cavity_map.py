# HackerRank: Cavity Map

n = int(input())
g = [input().strip() for _ in range(n)]
for i in range(n):
    r = ''
    for j in range(n):
        c = g[i][j]
        if 0 < i < n-1 and 0 < j < n-1 and c > max(g[i-1][j], g[i+1][j], g[i][j-1], g[i][j+1]):
            c = 'X'
        r += c
    print(r)
