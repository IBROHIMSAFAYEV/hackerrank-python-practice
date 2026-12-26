# HackerRank: Matrix Layer Rotation 
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'matrixRotation' function below.
#
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY matrix
#  2. INTEGER r
#

def matrixRotation(matrix, r):
    m, n, out = len(matrix), len(matrix[0]), [x[:] for x in matrix]
    for k in range(min(m, n) // 2):
        b, c = m - 1 - k, n - 1 - k
        p = [(k, j) for j in range(k, c)] + [(i, c) for i in range(k, b)]
        p += [(b, j) for j in range(c, k, -1)] + [(i, k) for i in range(b, k, -1)]
        for q, (i, j) in enumerate(p): u, v = p[(q + r) % len(p)]; out[i][j] = matrix[u][v]
    for x in out: print(*x)

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    m = int(first_multiple_input[0])

    n = int(first_multiple_input[1])

    r = int(first_multiple_input[2])

    matrix = []

    for _ in range(m):
        matrix.append(list(map(int, input().rstrip().split())))

    matrixRotation(matrix, r)
