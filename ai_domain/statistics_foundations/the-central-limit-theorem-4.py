# HackerRank: The Central Limit Theorem #4
# https://www.hackerrank.com/challenges/the-central-limit-theorem-4/problem

from statistics import NormalDist
n = NormalDist(500, 8)
print("%.2f" % n.inv_cdf(0.025))
print("%.2f" % n.inv_cdf(0.975))
