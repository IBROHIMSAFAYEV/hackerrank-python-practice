# HackerRank: Jenny's Subtrees

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'jennysSubtrees' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER r
#  3. 2D_INTEGER_ARRAY edges
#

def jennysSubtrees(n, r, edges):
    P = 2147483647
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u - 1].append(v - 1)
        adj[v - 1].append(u - 1)
    par = [0] * n
    acc = [0] * n
    down = [0] * n
    kinds = set()
    whole = False
    for x in range(n):
        # ball of radius r around x, level by level
        par[x] = -1
        order = [x]
        level = order
        for _ in range(r):
            nxt = []
            for u in level:
                p = par[u]
                for v in adj[u]:
                    if v != p:
                        par[v] = u
                        nxt.append(v)
            if not nxt:
                break
            order += nxt
            level = nxt
        size = len(order)
        if size == n:
            if whole:
                continue
            whole = True
        for u in order:
            acc[u] = 0
        for k in range(size - 1, 0, -1):
            u = order[k]
            y = (acc[u] + 912345677) % P
            y = (y * y % P * y + 1234567891) % P
            down[u] = y
            acc[par[u]] += y
        # reroot: hash of the ball seen from every node, summed up
        total = 0
        for k in range(size):
            u = order[k]
            if k:
                y = (acc[par[u]] - down[u] + 912345677) % P
                acc[u] += (y * y % P * y + 1234567891) % P
            y = (acc[u] + 192837465) % P
            total += y * y % P * y % P
        kinds.add((size, total))
    return len(kinds)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    r = int(first_multiple_input[1])

    edges = []

    for _ in range(n - 1):
        edges.append(list(map(int, input().rstrip().split())))

    result = jennysSubtrees(n, r, edges)

    fptr.write(str(result) + '\n')

    fptr.close()

