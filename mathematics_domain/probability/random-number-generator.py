# HackerRank: Random number generator
# https://www.hackerrank.com/challenges/random-number-generator/problem

from fractions import Fraction
for _ in range(int(input())):
    a, b, c = map(int, input().split())
    if c >= a + b:
        f = Fraction(1)
    else:
        f = Fraction(c * c - max(0, c - a) ** 2 - max(0, c - b) ** 2, 2 * a * b)
    print("%d/%d" % (f.numerator, f.denominator))
