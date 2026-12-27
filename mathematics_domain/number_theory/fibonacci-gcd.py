# HackerRank: Fibonacci GCD
# https://www.hackerrank.com/challenges/fibonacci-gcd/problem

import sys
from math import gcd
def fib(n, M):
    a, b = 0, 1
    for ch in bin(n)[2:]:
        c = a * (2 * b - a) % M
        d = (a * a + b * b) % M
        if ch == '1':
            a, b = d, (c + d) % M
        else:
            a, b = c, d
    return a
data = list(map(int, sys.stdin.read().split()))
g = 0
for x in data[1:data[0] + 1]:
    g = gcd(g, x)
print(fib(g, 10**9 + 7))
