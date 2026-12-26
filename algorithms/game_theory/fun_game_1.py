# HackerRank: Fun Game

for _ in range(int(input())):
    input()
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    p = sorted(zip(a, b), key=lambda t: -t[0] - t[1])
    d = sum(t[0] for t in p[::2]) - sum(t[1] for t in p[1::2])
    print('First' if d > 0 else 'Second' if d < 0 else 'Tie')
