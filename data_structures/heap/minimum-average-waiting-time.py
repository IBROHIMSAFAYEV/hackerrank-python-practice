# HackerRank: Minimum Average Waiting Time
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimumAverage' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY customers as parameter.
#

def minimumAverage(customers):
    from heapq import heappush, heappop
    customers.sort()
    n = len(customers)
    i = 0
    t = 0
    total = 0
    h = []
    while i < n or h:
        if not h and customers[i][0] > t:
            t = customers[i][0]
        while i < n and customers[i][0] <= t:
            heappush(h, (customers[i][1], customers[i][0]))
            i += 1
        l, a = heappop(h)
        t += l
        total += t - a
    return total // n

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    customers = []

    for _ in range(n):
        customers.append(list(map(int, input().rstrip().split())))

    result = minimumAverage(customers)

    fptr.write(str(result) + '\n')

    fptr.close()
