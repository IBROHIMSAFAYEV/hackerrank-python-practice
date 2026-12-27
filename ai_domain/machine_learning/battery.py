# HackerRank: Laptop Battery Life
# https://www.hackerrank.com/challenges/battery/problem

# battery lasts twice the charging time, capped at 8 hours (full after 4 h)
t = float(input())
print("%.2f" % min(2 * t, 8.0))
