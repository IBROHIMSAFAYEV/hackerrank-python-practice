# HackerRank: Lily's Homework

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'lilysHomework' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def lilysHomework(arr):
    def f(t):
        p, seen, c = {v: i for i, v in enumerate(t)}, [0] * len(t), 0
        for i in range(len(t)):
            if not seen[i]: c += 1
            while not seen[i]: seen[i], i = 1, p[arr[i]]
        return len(t) - (c)
    return min(f(sorted(arr)), f(sorted(arr)[::-1]))

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = lilysHomework(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
