# HackerRank: A or B

for _ in range(int(input())):
    k = int(input())
    v = [bin(int(input().strip(), 16))[2:] for _ in range(3)]
    L = max(map(len, v))
    a, b, c = [[int(ch) for ch in s.zfill(L)] for s in v]
    for i in range(L):
        if c[i] == 0:
            k -= a[i] + b[i]
            a[i] = b[i] = 0
        elif a[i] + b[i] == 0:
            b[i] = 1
            k -= 1
    if k < 0:
        print(-1)
        continue
    for i in range(L):
        if a[i] and k >= 2 - b[i]:
            k -= 2 - b[i]
            a[i] = 0
            b[i] = 1
    for w in (a, b):
        print('%X' % int(''.join(map(str, w)), 2))
