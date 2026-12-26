# HackerRank: Bigger is Greater

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'biggerIsGreater' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING w as parameter.
#

def biggerIsGreater(w):
    i = max([k for k in range(len(w) - 1) if w[k] < w[k + 1]], default=-1)
    if i < 0: return 'no answer'
    j = max(k for k in range(i + 1, len(w)) if w[k] > w[i])
    return w[:i] + w[j] + (w[i + 1:j] + w[i] + w[j + 1:])[::-1]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    T = int(input().strip())

    for T_itr in range(T):
        w = input()

        result = biggerIsGreater(w)

        fptr.write(result + '\n')

    fptr.close()
