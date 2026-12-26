# HackerRank: Nimble Game

for _ in range(int(input())):
    input()
    x = 0
    for i, v in enumerate(map(int, input().split())):
        if v % 2:
            x ^= i
    print('First' if x else 'Second')
