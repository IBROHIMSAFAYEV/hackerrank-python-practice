# HackerRank: Nice Clique
# https://www.hackerrank.com/challenges/niceclique/problem

from math import sqrt
def isqrt(n):
    r = int(sqrt(n))
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r
def sq(n):
    return isqrt(n) ** 2 == n
def isp(n):
    if n < 2:
        return False
    B = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in B:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in B:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
L = 100001
sv = bytearray([1]) * (L + 1)
pr = []
for i in range(2, L + 1):
    if sv[i]:
        pr.append(i)
        for j in range(i * i, L + 1, i):
            sv[j] = 0
def omega(n):
    c = 0
    for p in pr:
        if p * p * p > n:
            break
        if n % p == 0:
            c += 1
            while n % p == 0:
                n //= p
    if n == 1:
        return c
    if isp(n) or sq(n):
        return c + 1
    return c + 2
n = int(input())
c = [0] * 4
for d in map(int, input().split()):
    s = 1 if sq(d) or (d % 2 == 0 and sq(d // 2)) else 0
    c[(omega(d) % 2) * 2 + s] += 1
print(max(c[0], c[3]) + max(c[1], c[2]))
