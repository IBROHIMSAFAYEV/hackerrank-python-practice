# HackerRank: Harry Potter and the Floating Rocks
# https://www.hackerrank.com/challenges/harry-potter-and-the-floating-rocks/problem

from math import gcd
for _ in range(int(input())):
    a,b,c,d=map(int,input().split())
    print(gcd(abs(a-c),abs(b-d))-1)
