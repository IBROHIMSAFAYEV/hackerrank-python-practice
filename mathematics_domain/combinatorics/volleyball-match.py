# HackerRank: Volleyball Match
# https://www.hackerrank.com/challenges/volleyball-match/problem

from math import factorial as f
M = 10**9+7
a = int(input())
b = int(input())
if a < b:
    a, b = b, a
if a == 25 and b < 24:
    print(f(24+b)//f(24)//f(b) % M)
elif a > 25 and a-b == 2:
    print(f(48)//f(24)//f(24)*pow(2, b-24, M) % M)
else:
    print(0)
