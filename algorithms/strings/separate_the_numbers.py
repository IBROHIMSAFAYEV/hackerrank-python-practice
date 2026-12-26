# HackerRank: Separate the Numbers

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'separateNumbers' function below.
#
# The function accepts STRING s as parameter.
#

def separateNumbers(s):
    for ln in range(1, len(s) // 2 + 1):
        x = int(s[:ln])
        t = ''
        y = x
        while len(t) < len(s):
            t += str(y)
            y += 1
        if t == s:
            print('YES', x)
            return
    print('NO')

if __name__ == '__main__':
    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        separateNumbers(s)
