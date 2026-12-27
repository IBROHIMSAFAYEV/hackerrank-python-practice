# HackerRank: The Central Limit Theorem #2
# https://www.hackerrank.com/challenges/the-central-limit-theorem-2/problem

from statistics import NormalDist
print("%.4f" % NormalDist(240, 20).cdf(250))
