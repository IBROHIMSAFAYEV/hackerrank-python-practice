# HackerRank: The White Lotus And Caterpillar Game
# https://www.hackerrank.com/challenges/the-white-lotus-and-caterpillar-game/problem

n, m = map(int, input().split())
s = 0
for x in range(1, m + 1):
    near = min(m, x + 1) - max(1, x - 1) + 1
    s += near * (n - 1)
    s += max(0, m - x - 1) * max(n - 1, m - x)
    s += max(0, x - 2) * max(n - 1, x - 1)
print("%.10f" % (s / (m * m)))
