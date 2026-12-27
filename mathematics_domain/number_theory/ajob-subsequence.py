# HackerRank: Ajob Subsequence
# https://www.hackerrank.com/challenges/ajob-subsequence/problem

import sys
data = list(map(int, sys.stdin.read().split()))
for t in range(data[0]):
    n, k, p = data[1 + 3 * t:4 + 3 * t]
    n += 1
    k += 1
    f = [1] * p
    for i in range(1, p):
        f[i] = f[i - 1] * i % p
    r = 1
    while k or n:
        a, b = n % p, k % p
        if b > a:
            r = 0
            break
        r = r * f[a] * pow(f[b] * f[a - b], p - 2, p) % p
        n //= p
        k //= p
    print(r % p)
