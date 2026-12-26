# HackerRank: Gaming Array
for _ in range(int(input())):
    input()
    best = -1
    c = 0
    for v in map(int, input().split()):
        if v > best:
            best = v
            c += 1
    print('BOB' if c % 2 else 'ANDY')
