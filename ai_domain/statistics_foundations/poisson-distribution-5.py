# HackerRank: Poisson Distribution #5
# https://www.hackerrank.com/challenges/poisson-distribution-5/problem

from math import exp, factorial
p = lambda k, m: exp(-m) * m**k / factorial(k)
print("%.3f" % p(2, 1.2))
print("%.3f" % sum(p(k, 1.2) for k in range(3)))
print("%.3f" % p(5, 12))
print("%.3f" % (1 - sum(p(k, 48) for k in range(3))))
