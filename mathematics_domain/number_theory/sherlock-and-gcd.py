# HackerRank: Sherlock and GCD
# https://www.hackerrank.com/challenges/sherlock-and-gcd/problem

from math import gcd
from functools import reduce
for _ in range(int(input())):
    input()
    print("YES" if reduce(gcd, map(int, input().split())) == 1 else "NO")
