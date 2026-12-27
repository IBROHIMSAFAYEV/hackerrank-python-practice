# HackerRank: K Candy Store
# https://www.hackerrank.com/challenges/k-candy-store/problem

from math import factorial as f
for _ in range(int(input())):
    n=int(input())
    k=int(input())
    print(f(n+k-1)//f(k)//f(n-1)%10**9)
