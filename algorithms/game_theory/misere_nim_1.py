# HackerRank: Misere Nim

for _ in range(int(input())):
    input()
    x = 0
    a = list(map(int, input().split()))
    for v in a:
        x ^= v
    if max(a) <= 1:
        first = x == 0
    else:
        first = x != 0
    print('First' if first else 'Second')
