# HackerRank: Building a List
# https://www.hackerrank.com/challenges/building-a-list/problem

import sys
d = sys.stdin.read().split()
out = []
def rec(s, pre, i):
    for j in range(i, len(s)):
        q = pre + s[j]
        out.append(q)
        rec(s, q, j+1)
for t in range(int(d[0])):
    rec(sorted(d[2+2*t]), '', 0)
print('\n'.join(out))
