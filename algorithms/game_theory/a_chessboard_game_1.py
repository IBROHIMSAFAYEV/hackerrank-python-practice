# HackerRank: A Chessboard Game

for _ in range(int(input())):
    x, y = map(int, input().split())
    print('Second' if x % 4 in (1, 2) and y % 4 in (1, 2) else 'First')
