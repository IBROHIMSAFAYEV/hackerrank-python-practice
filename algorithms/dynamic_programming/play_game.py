# HackerRank: Bricks Game

for _ in range(int(input())):
    input()
    s = x = y = z = 0  # x, y, z: best scores starting 1, 2, 3 bricks further
    for v in reversed(list(map(int, input().split()))):
        s += v
        x, y, z = s - min(x, y, z), x, y
    print(x)
