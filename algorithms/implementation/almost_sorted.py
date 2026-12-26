# HackerRank: Almost Sorted
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'almostSorted' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def almostSorted(arr):
    s = sorted(arr); d = [i for i in range(len(arr)) if arr[i] != s[i]]
    if not d: return print('yes')
    l, r = d[0], d[-1]
    if len(d) == 2: print('yes'); print('swap', l + 1, r + 1)
    elif arr[l:r + 1][::-1] == s[l:r + 1]: print('yes'); print('reverse', l + 1, r + 1)
    else: print('no')

if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    almostSorted(arr)
