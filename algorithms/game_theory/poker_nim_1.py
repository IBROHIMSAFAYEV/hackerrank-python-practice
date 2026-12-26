# HackerRank: Poker Nim

for _ in range(int(input())):
    input()
    x = 0
    for v in map(int, input().split()):
        x ^= v
    print('First' if x else 'Second')
