# HackerRank: Sherlock and Moving Tiles
# https://www.hackerrank.com/challenges/sherlock-and-moving-tiles/problem

from math import sqrt
l,a,b=map(int,input().split())
for _ in range(int(input())):
    q=int(input())
    print("%.6f"%((l-sqrt(q))*sqrt(2)/abs(a-b)))
