# HackerRank: Binomial Distribution #1
# https://www.hackerrank.com/challenges/binomial-distribution-1/problem

from math import factorial as f
def b(k, n=4, p=0.8):
    return f(n) // f(k) // f(n - k) * p ** k * (1 - p) ** (n - k)
print("%.3f" % (b(3) + b(4)))
print("%.3f" % (b(0) + b(1)))
