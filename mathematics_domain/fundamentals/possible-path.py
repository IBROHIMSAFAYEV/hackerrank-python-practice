# HackerRank: Possible Path
# https://www.hackerrank.com/challenges/possible-path/problem

from math import gcd
for _ in range(int(input())):
    a,b,x,y=map(int,input().split())
    print("YES" if gcd(a,b)==gcd(x,y) else "NO")
