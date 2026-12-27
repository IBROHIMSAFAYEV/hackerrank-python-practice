# HackerRank: Correlation and Regression Lines - A Quick Recap #1
# https://www.hackerrank.com/challenges/correlation-and-regression-lines-6/problem

x = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
y = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]
mx, my = sum(x) / 10, sum(y) / 10
sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
sxx = sum((a - mx) ** 2 for a in x)
syy = sum((b - my) ** 2 for b in y)
print("%.3f" % (sxy / (sxx * syy) ** 0.5))
