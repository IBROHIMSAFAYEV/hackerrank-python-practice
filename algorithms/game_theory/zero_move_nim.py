# HackerRank: Zero-Move Nim

for _ in range(int(input())):
    input()
    x = 0
    for v in map(int, input().split()):
        x ^= v + 1 if v % 2 else v - 1
    print('W' if x else 'L')
