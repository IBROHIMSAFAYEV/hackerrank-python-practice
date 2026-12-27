# HackerRank: Lexicographic paths
# https://www.hackerrank.com/challenges/lexicographic-steps/problem

import sys
C = [[0]*22 for _ in range(22)]
for i in range(22):
    C[i][0] = 1
    for j in range(1, i+1):
        C[i][j] = C[i-1][j-1] + C[i-1][j]
d = list(map(int, sys.stdin.read().split()))
o = []
for t in range(d[0]):
    x, y, k = d[1+3*t:4+3*t]
    s = ''
    while x and y:
        c = C[x+y-1][y]
        if k < c:
            s += 'H'
            x -= 1
        else:
            k -= c
            s += 'V'
            y -= 1
    o.append(s + 'H'*x + 'V'*y)
print('\n'.join(o))
