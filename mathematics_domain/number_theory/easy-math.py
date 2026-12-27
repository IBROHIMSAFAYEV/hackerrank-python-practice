# HackerRank: Easy math
# https://www.hackerrank.com/challenges/easy-math/problem

def pf(x):
    r = []
    d = 2
    while d * d <= x:
        if x % d == 0:
            r.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        r.append(x)
    return r
for _ in range(int(input())):
    x = int(input())
    t = f = 0
    while x % 2 == 0:
        x //= 2
        t += 1
    while x % 5 == 0:
        x //= 5
        f += 1
    b = max(t - 2, f, 0)
    m = 9 * x
    phi = m
    for p in pf(m):
        phi = phi // p * (p - 1)
    o = phi
    for p in pf(phi):
        while o % p == 0 and pow(10, o // p, m) == 1:
            o //= p
    print(2 * o + b)
