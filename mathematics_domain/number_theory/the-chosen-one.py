# HackerRank: The Chosen One
# https://www.hackerrank.com/challenges/the-chosen-one/problem

from math import gcd
n = int(input())
a = list(map(int, input().split()))
if n == 1:
    d = 2
    while a[0] % d == 0:
        d += 1
    print(d)
else:
    suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf[i] = gcd(suf[i + 1], a[i])
    pre = 0
    for i in range(n):
        g = gcd(pre, suf[i + 1])
        if a[i] % g:
            print(g)
            break
        pre = gcd(pre, a[i])
