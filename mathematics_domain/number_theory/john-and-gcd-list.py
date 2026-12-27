# HackerRank: John and GCD list
# https://www.hackerrank.com/challenges/john-and-gcd-list/problem

from math import gcd
for _ in range(int(input())):
    n = int(input())
    a = [1] + list(map(int, input().split())) + [1]
    print(*[a[i] * a[i + 1] // gcd(a[i], a[i + 1]) for i in range(len(a) - 1)])
