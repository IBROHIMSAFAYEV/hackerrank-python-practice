# HackerRank: Shashank and List
# https://www.hackerrank.com/challenges/shashank-and-list/problem

import sys
M = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
r = 1
for a in d[1:d[0] + 1]:
    r = r * (1 + pow(2, a, M)) % M
print((r - 1) % M)
