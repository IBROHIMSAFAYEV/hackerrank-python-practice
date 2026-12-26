# HackerRank: The Power Sum

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'powerSum' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER X
#  2. INTEGER N
#

def powerSum(X, N):
    ways = [1] + [0] * X
    i = 1
    while i ** N <= X:
        p = i ** N
        for s in range(X, p - 1, -1):
            ways[s] += ways[s - p]
        i += 1
    return ways[X]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    X = int(input().strip())

    N = int(input().strip())

    result = powerSum(X, N)

    fptr.write(str(result) + '\n')

    fptr.close()
