# HackerRank: Breaking Sticks
# https://www.hackerrank.com/challenges/breaking-sticks/problem

N = 10 ** 6
b = bytearray([1]) * (N + 1)
for i in range(2, 1001):
    if b[i]:
        b[i * i::i] = bytes(len(range(i * i, N + 1, i)))
pr = [i for i in range(2, N + 1) if b[i]]
input()
t = 0
for n in map(int, input().split()):
    f = []
    m = n
    for p in pr:
        if p * p > m:
            break
        while m % p == 0:
            f.append(p)
            m //= p
    if m > 1:
        f.append(m)
    c = 1
    t += 1
    for p in reversed(f):
        c *= p
        t += c
print(t)
