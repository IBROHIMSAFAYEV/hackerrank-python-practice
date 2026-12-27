# HackerRank: Sherlock and Permutations
# https://www.hackerrank.com/challenges/sherlock-and-permutations/problem

from math import factorial as f
for _ in range(int(input())):
    n,m=map(int,input().split())
    print(f(n+m-1)//f(n)//f(m-1)%(10**9+7))
