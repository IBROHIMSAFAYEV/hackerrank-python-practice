# HackerRank: Mehta and his Laziness
# https://www.hackerrank.com/challenges/mehta-and-his-laziness/problem

from math import gcd
pr = [p for p in range(2, 1001) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
for _ in range(int(input())):
    n = int(input())
    m = n
    e2 = 0
    while m % 2 == 0:
        m //= 2
        e2 += 1
    t = e2 + 1
    s = e2 // 2
    sq = e2 % 2 == 0 and e2 > 0
    for p in pr:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            t *= e + 1
            s *= e // 2 + 1
            if e % 2:
                sq = False
    if m > 1:
        t *= 2
        sq = False
    t -= 1
    if sq:
        s -= 1
    if s == 0:
        print(0)
    else:
        g = gcd(s, t)
        print("%d/%d" % (s // g, t // g))
