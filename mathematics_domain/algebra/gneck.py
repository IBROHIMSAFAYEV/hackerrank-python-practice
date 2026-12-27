# HackerRank: Girlfriend & Necklace
# https://www.hackerrank.com/challenges/gneck/problem

import sys
P = 10**9 + 7
def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
pw = [[[1, 0, 1], [1, 0, 0], [0, 1, 0]]]
for _ in range(62):
    pw.append(mm(pw[-1], pw[-1]))
d = sys.stdin.read().split()
for s in d[1:1+int(d[0])]:
    n = int(s) - 1
    x, y, z = 2, 1, 1
    i = 0
    while n:
        if n & 1:
            a, b, c = pw[i]
            x, y, z = (a[0]*x+a[1]*y+a[2]*z) % P, (b[0]*x+b[1]*y+b[2]*z) % P, (c[0]*x+c[1]*y+c[2]*z) % P
        n >>= 1
        i += 1
    print(x)
