# HackerRank: The Central Limit Theorem #1
# https://www.hackerrank.com/challenges/the-central-limit-theorem-1/problem

from statistics import NormalDist
# z rounded to 2 decimals, as with a printed z-table
z = round((9800 - 49*205) / (7*15), 2)
print("%.4f" % NormalDist().cdf(z))
