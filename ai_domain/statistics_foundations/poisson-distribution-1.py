# HackerRank: Poisson Distribution #1
# https://www.hackerrank.com/challenges/poisson-distribution-1/problem

from math import exp, factorial
p = lambda k, m: exp(-m) * m**k / factorial(k)
print("%.3f" % p(5, 2.5))
