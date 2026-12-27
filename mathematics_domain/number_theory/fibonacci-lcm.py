# HackerRank: Fibonacci LCM
# https://www.hackerrank.com/challenges/fibonacci-lcm/problem

import sys
M = 10**9 + 7
def fib(n):
    a, b = 0, 1
    for ch in bin(n)[2:]:
        c = a * (2 * b - a) % M
        d = (a * a + b * b) % M
        if ch == '1':
            a, b = d, (c + d) % M
        else:
            a, b = c, d
    return a
def fac(n):
    r = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            r.append((p, e))
        p += 1
    if n > 1:
        r.append((n, 1))
    return r
def main():
    data = list(map(int, sys.stdin.read().split()))
    D = set()
    primes = set()
    for a in set(data[1:data[0] + 1]):
        ds = [1]
        for p, e in fac(a):
            primes.add(p)
            new = []
            q = 1
            for _ in range(e + 1):
                new += [x * q for x in ds]
                q *= p
            ds = new
        D.update(ds)
    L = sorted(D)
    c = dict((x, 1) for x in L)
    for p in primes:
        for x in L:
            if x % p == 0:
                c[x // p] -= c[x]
    num = den = 1
    for x in L:
        if c[x]:
            f = fib(x)
            if f == 0:
                print(0)
                return
            if c[x] > 0:
                num = num * pow(f, c[x], M) % M
            else:
                den = den * pow(f, -c[x], M) % M
    print(num * pow(den, M - 2, M) % M)
main()
