# HackerRank: The Central Limit Theorem #6
# https://www.hackerrank.com/challenges/the-central-limit-theorem-6/problem

from statistics import NormalDist
z = NormalDist().inv_cdf(0.995)
print("%.1f" % ((20000 - 74000 + 11*50000 + z*10000*11**0.5) / 11))
