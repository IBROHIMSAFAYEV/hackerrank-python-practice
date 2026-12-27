# HackerRank: The Central Limit Theorem #3
# https://www.hackerrank.com/challenges/the-central-limit-theorem-3/problem

from statistics import NormalDist
n = NormalDist(500, 8)
print("%.4f" % (n.cdf(510) - n.cdf(490)))
