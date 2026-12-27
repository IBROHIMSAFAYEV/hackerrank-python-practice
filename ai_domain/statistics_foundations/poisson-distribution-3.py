# HackerRank: Poisson Distribution #3
# https://www.hackerrank.com/challenges/poisson-distribution-3/problem

from math import exp, factorial
p = lambda k, m: exp(-m) * m**k / factorial(k)
print("%.3f" % p(0, 3))
print("%.3f" % (1 - p(0, 6) - p(1, 6)))
