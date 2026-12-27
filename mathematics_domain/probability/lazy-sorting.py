# HackerRank: Lazy Sorting
# https://www.hackerrank.com/challenges/lazy-sorting/problem

from math import factorial
from collections import Counter
n = int(input())
a = list(map(int, input().split()))
if a == sorted(a):
    print("0.000000")
else:
    r = factorial(len(a))
    for c in Counter(a).values():
        r //= factorial(c)
    print("%d.000000" % r)
