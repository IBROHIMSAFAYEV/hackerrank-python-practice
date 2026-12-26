# HackerRank: Alice and Bob's Silly Game

N = 100001
s = [1] * N
s[0] = s[1] = 0
for i in range(2, 400):
    if s[i]:
        for j in range(i * i, N, i):
            s[j] = 0
for i in range(1, N):
    s[i] += s[i - 1]
for _ in range(int(input())):
    print('Alice' if s[int(input())] % 2 else 'Bob')
