# HackerRank: Ema's Supercomputer

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'twoPluses' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING_ARRAY grid as parameter.
#

def twoPluses(grid):
    c = {(i, j) for i, x in enumerate(grid) for j, y in enumerate(x) if y == 'G'}
    d = [range(-k, k + 1) for k in range(8)]
    p = [{(i + t, j) for t in q} | {(i, j + t) for t in q} for i, j in c for q in d]
    p = [x for x in p if x <= c]
    return max([len(x) * len(y) for x in p for y in p if not x & y] + [0])

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    grid = []

    for _ in range(n):
        grid_item = input()
        grid.append(grid_item)

    result = twoPluses(grid)

    fptr.write(str(result) + '\n')

    fptr.close()
