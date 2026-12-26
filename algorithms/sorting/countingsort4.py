# HackerRank: The Full Counting Sort

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'countSort' function below.
#
# The function accepts 2D_STRING_ARRAY arr as parameter.
#

def countSort(arr):
    h, b = len(arr) // 2, [[] for _ in range(100)]
    for i, (x, s) in enumerate(arr): b[int(x)].append('-' if i < h else s)
    print(' '.join(s for g in b for s in g))

if __name__ == '__main__':
    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(input().rstrip().split())

    countSort(arr)
