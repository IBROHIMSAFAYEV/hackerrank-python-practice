# HackerRank: Day 4: Normal Distribution #2
# https://www.hackerrank.com/challenges/normal-distribution-2/problem

from math import erf, sqrt
def cdf(x, m=20.0, s=2.0):
    return 0.5 * (1 + erf((x - m) / (s * sqrt(2))))
print("%.3f" % cdf(19.5))
print("%.3f" % (cdf(22) - cdf(20)))
