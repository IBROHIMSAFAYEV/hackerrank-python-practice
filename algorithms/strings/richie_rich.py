# HackerRank: Highest Value Palindrome

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'highestValuePalindrome' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING s
#  2. INTEGER n
#  3. INTEGER k
#

def highestValuePalindrome(s, n, k):
    a = list(s)
    changed = [False] * n
    for i in range(n // 2):
        j = n - 1 - i
        if a[i] != a[j]:
            a[i] = a[j] = max(a[i], a[j])
            changed[i] = True
            k -= 1
    if k < 0:
        return '-1'
    for i in range(n // 2):
        if a[i] != '9':
            cost = 1 if changed[i] else 2
            if k >= cost:
                a[i] = a[n - 1 - i] = '9'
                k -= cost
    if n % 2 and k > 0:
        a[n // 2] = '9'
    return ''.join(a)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    s = input()

    result = highestValuePalindrome(s, n, k)

    fptr.write(result + '\n')

    fptr.close()
