# HackerRank: The Central Limit Theorem #5
# https://www.hackerrank.com/challenges/the-central-limit-theorem-5/problem

from statistics import NormalDist
print("%.4f" % NormalDist(74000 + 11*(47000-50000), 10000*11**0.5).cdf(20000))
