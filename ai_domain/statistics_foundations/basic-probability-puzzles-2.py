# HackerRank: Basic Probability Puzzles #2
# https://www.hackerrank.com/challenges/basic-probability-puzzles-2/problem

from fractions import Fraction as F
print(F(sum(a+b == 6 and a != b for a in range(1,7) for b in range(1,7)), 36))
