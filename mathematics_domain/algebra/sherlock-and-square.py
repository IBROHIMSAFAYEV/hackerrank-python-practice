# HackerRank: Sherlock and Square
# https://www.hackerrank.com/challenges/sherlock-and-square/problem

M = 10**9 + 7
for _ in range(int(input())):
    print((pow(2, int(input()) + 1, M) + 2) % M)
