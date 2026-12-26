# HackerRank: The Time in Words

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'timeInWords' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER h
#  2. INTEGER m
#

def timeInWords(h, m):
    w = 'zero one two three four five six seven eight nine ten eleven twelve'.split()
    w += 'thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
    w += ['twenty ' + x for x in w[1:10]]
    if m == 0: return w[h] + " o' clock"
    k = min(m, 60 - m)
    q = {1: 'one minute', 15: 'quarter', 30: 'half'}.get(k) or w[k] + ' minutes'
    return q + (' past ' + w[h] if m <= 30 else ' to ' + w[h % 12 + 1])

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    h = int(input().strip())

    m = int(input().strip())

    result = timeInWords(h, m)

    fptr.write(result + '\n')

    fptr.close()
