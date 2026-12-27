# HackerRank: Number of M-Coprime Arrays
# https://www.hackerrank.com/challenges/number-of-m-coprime-arrays/problem

from math import isqrt
M = 10**9 + 7
N = 10**6 + 10
s = bytearray([1]) * N
for i in range(2, 1001):
    if s[i]:
        s[i * i::i] = bytes(len(range(i * i, N, i)))
P = [i for i in range(2, N) if s[i]]
def prime(n):
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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
def exps(m):
    r = []
    for p in P:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            r.append(e)
        if p * p * p > m:
            break
    if m > 1:
        q = isqrt(m)
        if q * q == m:
            r.append(2)
        elif m < 10**6 and all(m % d for d in range(2, q + 1)) or m >= 10**6 and prime(m):
            r.append(1)
        else:
            r += [1, 1]
    return r
def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return ((a * e + b * g) % M, (a * f + b * h) % M, (c * e + d * g) % M, (c * f + d * h) % M)
def cnt(n, e):
    R = (1, 0, 0, 1)
    A = (1, 1, e, 0)
    while n:
        if n & 1:
            R = mul(R, A)
        A = mul(A, A)
        n >>= 1
    return (R[0] + R[2]) % M
for _ in range(int(input())):
    n, m = map(int, input().split())
    r = 1
    for e in exps(m):
        r = r * cnt(n, e) % M
    print(r)
