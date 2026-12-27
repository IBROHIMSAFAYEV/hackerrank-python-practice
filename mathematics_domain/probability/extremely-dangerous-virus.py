# HackerRank: Extremely Dangerous Virus
# https://www.hackerrank.com/challenges/extremely-dangerous-virus/problem

a, b, t = map(int, input().split())
M = 10 ** 9 + 7
print(pow((a + b) * pow(2, M - 2, M) % M, t, M))
