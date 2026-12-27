# HackerRank: Normal Distribution #3
# https://www.hackerrank.com/challenges/normal-distribution-3/problem

from math import erf, sqrt
def cdf(x, m=70.0, s=10.0):
    return 0.5 * (1 + erf((x - m) / (s * sqrt(2))))
print("%.2f" % (100 * (1 - cdf(80))))
print("%.2f" % (100 * (1 - cdf(60))))
print("%.2f" % (100 * cdf(60)))
