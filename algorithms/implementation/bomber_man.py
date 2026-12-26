# HackerRank: The Bomberman Game

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'bomberMan' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. INTEGER n
#  2. STRING_ARRAY grid
#

def bomberMan(n, grid):
    R, C = range(len(grid)), range(len(grid[0]))
    if n == 1: return grid
    if n % 2 == 0: return ['O' * len(C)] * len(R)
    for _ in range(1 + (n // 2 + 1) % 2):
        b = {(i, j) for i in R for j in C if grid[i][j] == 'O'}
        z = [(0, 0), (0, 1), (1, 0), (0, -1), (-1, 0)]
        grid = [''.join('.' if any((i + x, j + y) in b for x, y in z) else 'O' for j in C) for i in R]
    return grid

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    r = int(first_multiple_input[0])

    c = int(first_multiple_input[1])

    n = int(first_multiple_input[2])

    grid = []

    for _ in range(r):
        grid_item = input()
        grid.append(grid_item)

    result = bomberMan(n, grid)

    fptr.write('\n'.join(result))
    fptr.write('\n')

    fptr.close()
