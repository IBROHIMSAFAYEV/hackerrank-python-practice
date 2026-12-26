# HackerRank: Stock Maximize

for _ in range(int(input())):
    input()
    b = r = 0
    for x in reversed(list(map(int, input().split()))):
        b = max(b, x)
        r += b - x
    print(r)
