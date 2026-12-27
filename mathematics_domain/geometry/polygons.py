# HackerRank: Polygons
# https://www.hackerrank.com/challenges/polygons/problem

import sys
P = 1000003
F = [1] * P
for i in range(1, P):
    F[i] = F[i - 1] * i % P
def fact(n):
    e = 0; r = 1
    while n:
        r = r * F[n % P] % P
        n //= P
        e += n
        if n & 1:
            r = P - r
    return e, r
def main():
    d = list(map(int, sys.stdin.read().split()))
    for i in range(d[0]):
        n = d[1 + 2 * i]; k = d[2 + 2 * i]
        if k > n - 3:
            print(0); continue
        # C(n-3,k) * C(n+k-1,k) / (k+1)
        e = 0; num = 1; den = 1
        for t in (n - 3, n + k - 1):
            a, r = fact(t); e += a; num = num * r % P
        for t in (k + 1, n - 3 - k, k, n - 1):
            a, r = fact(t); e -= a; den = den * r % P
        print(0 if e > 0 else num * pow(den, P - 2, P) % P)
main()
