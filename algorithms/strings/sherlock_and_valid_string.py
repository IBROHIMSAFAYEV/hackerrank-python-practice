# HackerRank: Sherlock and the Valid String
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'isValid' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def isValid(s):
    from collections import Counter
    f = Counter(s)
    if len(set(f.values())) == 1:
        return 'YES'
    for c in f:
        g = dict(f)
        g[c] -= 1
        if len({v for v in g.values() if v}) <= 1:
            return 'YES'
    return 'NO'

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    result = isValid(s)

    fptr.write(result + '\n')

    fptr.close()
