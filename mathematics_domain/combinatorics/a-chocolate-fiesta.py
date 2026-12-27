# HackerRank: A Chocolate Fiesta
# https://www.hackerrank.com/challenges/a-chocolate-fiesta/problem

n = int(input())
a = list(map(int, input().split()))
M = 10**9+7
if any(x & 1 for x in a):
    n -= 1
print((pow(2, n, M) - 1) % M)
