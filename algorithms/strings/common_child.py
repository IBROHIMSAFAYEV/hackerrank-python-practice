# HackerRank: Common Child

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'commonChild' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING s1
#  2. STRING s2
#

def commonChild(s1, s2):
    # bit-parallel LCS using big integers
    masks = {}
    for i, c in enumerate(s1):
        masks[c] = masks.get(c, 0) | (1 << i)
    full = (1 << len(s1)) - 1
    v = full
    for c in s2:
        u = v & masks.get(c, 0)
        v = ((v + u) | (v - u)) & full
    return len(s1) - bin(v).count('1')

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s1 = input()

    s2 = input()

    result = commonChild(s1, s2)

    fptr.write(str(result) + '\n')

    fptr.close()
