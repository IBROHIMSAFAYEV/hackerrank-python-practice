# HackerRank: Anti-Palindromic Strings
# https://www.hackerrank.com/challenges/antipalindromic-strings/problem

import sys
P = 10**9+7
d = list(map(int, sys.stdin.read().split()))
o = []
for t in range(d[0]):
    n, m = d[1+2*t], d[2+2*t]
    if n == 1:
        o.append(m % P)
    elif m == 1:
        o.append(0)
    else:
        o.append(m*(m-1) % P*pow(m-2, n-2, P) % P)
print('\n'.join(map(str, o)))
