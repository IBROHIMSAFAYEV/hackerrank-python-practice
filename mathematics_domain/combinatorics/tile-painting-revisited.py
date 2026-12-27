# HackerRank: Tile Painting: Revisited!
# https://www.hackerrank.com/challenges/tile-painting-revisited/problem

from math import isqrt
M = 10**9+7
for _ in range(int(input())):
    N = int(input())
    n = N-1
    r = isqrt(n)
    t = 0
    for d in range(1, r+1):
        q = n//d
        t += N*q - d*(q*(q+1)//2)
    s = r*(r+1)//2
    print((N + 2*t - (N*r*r - s*s)) % M)
