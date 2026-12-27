# HackerRank: Number of Subsets
# https://www.hackerrank.com/challenges/number-of-subsets/problem

M = 10 ** 9 + 7
for _ in range(int(input())):
    n = int(input())
    print(pow(2, (pow(2, n, M - 1) - n) % (M - 1), M))
