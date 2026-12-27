# HackerRank: Tower 3-coloring
# https://www.hackerrank.com/challenges/tower-3-coloring/problem

M = 10**9 + 7
n = int(input())
print(pow(3, pow(3, n, M - 1), M))
