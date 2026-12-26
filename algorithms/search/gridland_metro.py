# HackerRank: Gridland Metro

n, m, k = map(int, input().split())
rows = {}
for _ in range(k):
    r, a, b = map(int, input().split())
    rows.setdefault(r, []).append((a, b))
total = n * m
for tracks in rows.values():
    tracks.sort()
    end = 0
    for a, b in tracks:
        if b > end:
            total -= b - max(a - 1, end)
            end = b
print(total)
