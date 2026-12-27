# HackerRank: Hyperspace Travel
# https://www.hackerrank.com/challenges/hyperspace-travel/problem

import sys
d = list(map(int, sys.stdin.buffer.read().split()))
n, m = d[0], d[1]
print(*[sorted(d[2+j:2+n*m:m])[(n-1)//2] for j in range(m)])
