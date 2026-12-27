# HackerRank: Superpowers of 2
# https://www.hackerrank.com/challenges/superpowers/problem

a, b = map(int, input().split())
x = 2 % b
for _ in range(a):
    x = x * x % b
print(x)
