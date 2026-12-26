# HackerRank: Alien Languages

from operator import mul
M = 100000007
for _ in range(int(input())):
    n, m = map(int, input().split())
    c = [0] * (n + 2)
    for i in range(n // 2 + 1, n + 1):
        c[i] = 1
    W = []
    while any(c):
        s = [0] * (n + 2)
        for i in range(n, 0, -1):
            s[i] = (s[i + 1] + c[i]) % M
        W.append(s[1])
        c = [0] * (n + 2)
        for i in range(1, n // 2 + 1):
            c[i] = s[2 * i]
    W.reverse()
    k = len(W)
    f = [0] * k + [1]
    for i in range(m):
        f.append(sum(map(mul, W, f[-k:])) % M)
    print(f[-1])
