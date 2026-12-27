# HackerRank: Primitive Problem
# https://www.hackerrank.com/challenges/primitive-problem/problem

p = int(input())
if p == 2:
    print(1, 1)
else:
    m = p - 1
    phi = m
    fs = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            fs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.append(m)
    for f in fs:
        phi = phi // f * (f - 1)
    g = 2
    while any(pow(g, (p - 1) // f, p) == 1 for f in fs):
        g += 1
    print(g, phi)
