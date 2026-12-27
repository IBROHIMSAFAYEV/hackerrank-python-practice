# HackerRank: Correlation and Regression Lines - A quick recap #3
# https://www.hackerrank.com/challenges/correlation-and-regression-lines-8/problem

x = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
y = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]
mx, my = sum(x) / 10, sum(y) / 10
b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
print("%.1f" % (my + b * (10 - mx)))
