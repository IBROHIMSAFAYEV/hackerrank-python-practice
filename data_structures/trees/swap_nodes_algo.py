# HackerRank: Swap Nodes [Algo]

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'swapNodes' function below.
#
# The function is expected to return a 2D_INTEGER_ARRAY.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY indexes
#  2. INTEGER_ARRAY queries
#

def swapNodes(indexes, queries):
    result = []
    for k in queries:
        level = [1]
        depth = 1
        while level:
            if depth % k == 0:
                for v in level:
                    indexes[v - 1].reverse()
            level = [c for v in level for c in indexes[v - 1] if c != -1]
            depth += 1
        order, stack, cur = [], [], 1
        while stack or cur != -1:
            while cur != -1:
                stack.append(cur)
                cur = indexes[cur - 1][0]
            cur = stack.pop()
            order.append(cur)
            cur = indexes[cur - 1][1]
        result.append(order)
    return result

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    indexes = []

    for _ in range(n):
        indexes.append(list(map(int, input().rstrip().split())))

    queries_count = int(input().strip())

    queries = []

    for _ in range(queries_count):
        queries_item = int(input().strip())
        queries.append(queries_item)

    result = swapNodes(indexes, queries)

    fptr.write('\n'.join([' '.join(map(str, x)) for x in result]))
    fptr.write('\n')

    fptr.close()
