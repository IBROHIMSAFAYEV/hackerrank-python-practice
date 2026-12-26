# HackerRank: Two Characters

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'alternate' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def alternate(s):
    best = 0
    letters = sorted(set(s))
    for i in range(len(letters)):
        for j in range(i + 1, len(letters)):
            t = [c for c in s if c == letters[i] or c == letters[j]]
            if all(x != y for x, y in zip(t, t[1:])):
                best = max(best, len(t))
    return best

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    l = int(input().strip())

    s = input()

    result = alternate(s)

    fptr.write(str(result) + '\n')

    fptr.close()
