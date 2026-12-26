# HackerRank: Interval Selection

for _ in range(int(input())):
    v = [tuple(map(int, input().split())) for _ in range(int(input()))]
    v.sort(key=lambda t: t[1])
    x = y = r = 0  # last ends of the two tracks, x >= y
    for a, b in v:
        if a > x:
            x = b
            r += 1
        elif a > y:
            x, y = b, x
            r += 1
    print(r)
