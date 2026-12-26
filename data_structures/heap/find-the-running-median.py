# HackerRank: Find the Running Median
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'runningMedian' function below.
#
# The function is expected to return a DOUBLE_ARRAY.
# The function accepts INTEGER_ARRAY a as parameter.
#

def runningMedian(a):
    from heapq import heappush, heappushpop
    lo = []
    hi = []
    res = []
    for x in a:
        if len(lo) == len(hi):
            heappush(lo, -heappushpop(hi, x))
            res.append(float(-lo[0]))
        else:
            heappush(hi, -heappushpop(lo, -x))
            res.append((hi[0] - lo[0]) / 2)
    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    a_count = int(input().strip())

    a = []

    for _ in range(a_count):
        a_item = int(input().strip())
        a.append(a_item)

    result = runningMedian(a)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
