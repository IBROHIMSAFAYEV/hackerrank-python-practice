# HackerRank: Hackonacci Matrix Rotations
# https://www.hackerrank.com/challenges/hackonacci-matrix-rotations/problem

import sys
d = list(map(int, sys.stdin.read().split()))
n, q = d[0], d[1]
# parity of hackonacci has period 7
par = [1, 1, 0, 1, 0, 0, 1]
cnt = [0] * 7
for i in range(1, n + 1):
    cnt[i % 7] += 1

def cell(i, j):
    return par[(i * j) ** 2 % 7]

r90 = r180 = 0
for i in range(7):
    for j in range(7):
        w = cnt[i] * cnt[j]
        c = cell(i, j)
        if c != cell((n + 1 - j) % 7, i):
            r90 += w
        if c != cell((n + 1 - i) % 7, (n + 1 - j) % 7):
            r180 += w
res = [0, r90, r180, r90]
for x in d[2:2 + q]:
    print(res[(x // 90) % 4])
