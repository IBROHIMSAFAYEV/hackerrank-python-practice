# HackerRank: Bob and Ben

for _ in range(int(input())):
    x = 0
    for _ in range(int(input())):
        m = int(input().split()[0])
        if m == 2:
            continue
        x ^= 1 if m % 2 else 2
    print('BOB' if x else 'BEN')
