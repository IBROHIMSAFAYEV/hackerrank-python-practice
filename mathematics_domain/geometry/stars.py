# HackerRank: Stars
# https://www.hackerrank.com/challenges/stars/problem

n = int(input())
p = [tuple(map(int, input().split())) for _ in range(n)]
tot = sum(q[2] for q in p)
best = 0
for i in range(n):
    xi, yi, vi = p[i]
    for j in range(i + 1, n):
        xj, yj, vj = p[j]
        dx = xj - xi; dy = yj - yi
        s = 0
        for k in range(n):
            if k != i and k != j:
                x, y, v = p[k]
                if dx * (y - yi) - dy * (x - xi) > 0:
                    s += v
        for t in (s, s + vi, s + vj, s + vi + vj):
            best = max(best, min(t, tot - t))
print(best)
