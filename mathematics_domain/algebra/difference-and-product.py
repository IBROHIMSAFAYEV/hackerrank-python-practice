# HackerRank: Difference and Product
# https://www.hackerrank.com/challenges/difference-and-product/problem

from math import isqrt
for _ in range(int(input())):
    d, p = map(int, input().split())
    disc = d * d + 4 * p
    if d < 0 or disc < 0:
        print(0)
        continue
    r = isqrt(disc)
    if r * r != disc:
        print(0)
        continue
    print((2 if r else 1) * (2 if d else 1))
