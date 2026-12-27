# HackerRank: Correlation and Regression Lines - A Quick Recap #5
# https://www.hackerrank.com/challenges/correlation-and-regression-lines-5/problem

# b_yx = 4/5, b_xy = 9/20, r^2 = b_yx * b_xy, sigma_y = b_yx * sigma_x / r
byx, bxy, sx = 4 / 5, 9 / 20, 3
r = (byx * bxy) ** 0.5
print("%.1f" % ((byx * sx / r) ** 2))
