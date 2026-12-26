# HackerRank: New Year Game

for _ in range(int(input())):
    input()
    c = [0] * 3
    for v in map(int, input().split()):
        c[v % 3] += 1
    print('Koca' if c[1] % 2 == 0 and c[2] % 2 == 0 else 'Balsa')
