# HackerRank: Cheese and Random Toppings
# https://www.hackerrank.com/challenges/cheese-and-random-toppings/problem

pr = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
F = {}
for p in pr:
    f = [1]
    for i in range(1, p):
        f.append(f[-1] * i % p)
    F[p] = f
def lucas(n, r, p):
    f = F[p]
    c = 1
    while n or r:
        a, b = n % p, r % p
        if b > a:
            return 0
        c = c * f[a] * pow(f[b] * f[a - b], p - 2, p) % p if p > 2 else c
        n //= p
        r //= p
    return c
for _ in range(int(input())):
    n, r, m = map(int, input().split())
    x = 0
    for p in pr:
        if m % p == 0:
            q = m // p
            x += lucas(n, r, p) * q * pow(q % p, p - 2, p) if p > 2 else lucas(n, r, p) * q
    print(x % m)
