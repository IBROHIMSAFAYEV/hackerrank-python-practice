# HackerRank: Basic Probability Puzzles #1
# https://www.hackerrank.com/challenges/basic-probability-puzzles-1/problem

from fractions import Fraction as F
print(F(sum(a+b <= 9 for a in range(1,7) for b in range(1,7)), 36))
