# HackerRank: Restaurant
# https://www.hackerrank.com/challenges/restaurant/problem

from math import gcd
for _ in range(int(input())):
    a,b=map(int,input().split())
    print(a*b//gcd(a,b)**2)
