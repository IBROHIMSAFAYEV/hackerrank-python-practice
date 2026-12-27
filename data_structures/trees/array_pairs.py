# HackerRank: Array Pairs

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'solve' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

def solve(arr):
    from bisect import bisect_left, bisect_right
    from array import array
    n = len(arr)
    left = [0] * n
    right = [n - 1] * n
    st = []
    for i in range(n):
        x = arr[i]
        while st and arr[st[-1]] < x:
            right[st.pop()] = i - 1
        left[i] = st[-1] + 1 if st else 0
        st.append(i)
    vals = sorted(set(arr))
    size = len(vals)
    low = vals[0]
    total = -arr.count(1)
    # queries "how many of the first p elements have rank <= k", linked per p
    head = [-1] * (n + 1)
    nxt = array('i')
    key = array('i')
    for m in range(n):
        big = arr[m]
        l = left[m]
        r = right[m]
        if m - l <= r - m:
            a, b, ql, qr = l, m, m, r + 1
        else:
            a, b, ql, qr = m, r, l, m + 1
        lim = big // low
        for i in range(a, b + 1):
            x = arr[i]
            if x > lim:
                continue
            if x == 1:
                total += qr - ql
                continue
            k = bisect_right(vals, big // x)
            nxt.append(head[ql])
            head[ql] = len(key)
            key.append(-k)
            nxt.append(head[qr])
            head[qr] = len(key)
            key.append(k)
    bit = [0] * (size + 1)
    for p in range(1, n + 1):
        k = bisect_left(vals, arr[p - 1]) + 1
        while k <= size:
            bit[k] += 1
            k += k & -k
        q = head[p]
        while q >= 0:
            k = key[q]
            if k > 0:
                while k:
                    total += bit[k]
                    k &= k - 1
            else:
                k = -k
                while k:
                    total -= bit[k]
                    k &= k - 1
            q = nxt[q]
    return total

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    arr_count = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = solve(arr)

    fptr.write(str(result) + '\n')

    fptr.close()
