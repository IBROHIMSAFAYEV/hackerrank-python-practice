# HackerRank: Day 4: Normal Distribution #1
# https://www.hackerrank.com/challenges/normal-distribution-1/problem

from math import erf, sqrt
def cdf(x, m=30.0, s=4.0):
    return 0.5 * (1 + erf((x - m) / (s * sqrt(2))))
print("%.3f" % cdf(40))
print("%.3f" % (1 - cdf(21)))
print("%.3f" % (cdf(35) - cdf(30)))
