# HackerRank: Easy GCD
# https://www.hackerrank.com/challenges/easy-gcd-1/problem

from math import gcd
from functools import reduce
n, k = map(int, input().split())
g = reduce(gcd, map(int, input().split()))
p = g
d = 2
while d * d <= g:
    if g % d == 0:
        p = d
        break
    d += 1
print(k // p * p)
