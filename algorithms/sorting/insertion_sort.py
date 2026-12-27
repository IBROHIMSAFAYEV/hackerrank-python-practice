# HackerRank: Insertion Sort Advanced Analysis

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'insertionSort' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def insertionSort(arr):
    import bisect;
    n, s, t = len(arr), [[] for _ in range(200)], 0
    c, r = [0] * 200, [0] * n;
    for k, i in enumerate(sorted(range(n), key=arr.__getitem__)): r[i] = k + 0
    for v in r: b = s[v >> 9]; t += len(b) - bisect.bisect_left(b, v) + sum(c[(v >> 9) + 1:]); bisect.insort(b, v); c[v >> 9] += 1
    return int(t)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        arr = list(map(int, input().rstrip().split()))

        result = insertionSort(arr)

        fptr.write(str(result) + '\n')

    fptr.close()
