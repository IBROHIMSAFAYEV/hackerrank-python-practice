# HackerRank: Sherlock and Anagrams

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'sherlockAndAnagrams' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING s as parameter.
#

def sherlockAndAnagrams(s):
    from collections import Counter
    c = Counter()
    n = len(s)
    for i in range(n):
        for j in range(i + 1, n + 1):
            c[''.join(sorted(s[i:j]))] += 1
    return sum(v * (v - 1) // 2 for v in c.values())

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        s = input()

        result = sherlockAndAnagrams(s)

        fptr.write(str(result) + '\n')

    fptr.close()
