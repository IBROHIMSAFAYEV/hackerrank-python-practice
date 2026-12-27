# HackerRank: Summing the N series
# https://www.hackerrank.com/challenges/summing-the-n-series/problem

for _ in range(int(input())):
    n=int(input())
    print(n*n%(10**9+7))
