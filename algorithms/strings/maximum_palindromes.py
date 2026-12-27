# HackerRank: Maximum Palindromes

#!/bin/python3

import math
import os
import random
import re
import sys

MOD = 10**9 + 7

#
# Complete the 'initialize' function below.
#
# The function accepts STRING s as parameter.
#

def initialize(s):
    global pre, fact, inv
    n = len(s)
    fact = [1] * (n + 2)
    for i in range(1, n + 2):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (n + 2)
    inv[n + 1] = pow(fact[n + 1], MOD - 2, MOD)
    for i in range(n + 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    cur = [0] * 26
    pre = [tuple(cur)]
    for c in s:
        cur[ord(c) - 97] += 1
        pre.append(tuple(cur))

#
# Complete the 'answerQuery' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER l
#  2. INTEGER r
#

def answerQuery(l, r):
    odd = 0
    tot = 0
    res = 1
    for x, y in zip(pre[l - 1], pre[r]):
        d = y - x
        if d:
            odd += d & 1
            d >>= 1
            if d > 1:
                res = res * inv[d] % MOD
            tot += d
    return res * fact[tot] % MOD * max(1, odd) % MOD

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    s = input()

    initialize(s)

    q = int(input().strip())

    for q_itr in range(q):
        first_multiple_input = input().rstrip().split()

        l = int(first_multiple_input[0])

        r = int(first_multiple_input[1])

        result = answerQuery(l, r)

        fptr.write(str(result) + '\n')

    fptr.close()
