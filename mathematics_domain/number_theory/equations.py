# HackerRank: Equations
# https://www.hackerrank.com/challenges/equations/problem

n = int(input())
s = bytearray([1]) * (n + 1)
r = 1
for p in range(2, n + 1):
    if s[p]:
        if p * p <= n:
            s[p * p::p] = bytes(len(range(p * p, n + 1, p)))
        e = 0
        q = n
        while q:
            q //= p
            e += q
        r = r * (2 * e + 1) % 1000007
print(r % 1000007)
