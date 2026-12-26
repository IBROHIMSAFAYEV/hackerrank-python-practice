# HackerRank: Vertical Rooks

for _ in range(int(input())):
    n = int(input())
    a = [int(input()) for _ in range(n)]
    b = [int(input()) for _ in range(n)]
    x = 0
    for p, q in zip(a, b):
        x ^= abs(p - q) - 1
    print('player-2' if x else 'player-1')
