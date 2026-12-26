# HackerRank: Forming a Magic Square

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'formingMagicSquare' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY s as parameter.
#

def formingMagicSquare(s):
    g = '816357492 834159672 618753294 672159834 492357816 438951276 294753618 276951438'
    f = sum(s, [])
    return min(sum(abs(a - int(b)) for a, b in zip(f, m)) for m in g.split())

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = []

    for _ in range(3):
        s.append(list(map(int, input().rstrip().split())))

    result = formingMagicSquare(s)

    fptr.write(str(result) + '\n')

    fptr.close()
