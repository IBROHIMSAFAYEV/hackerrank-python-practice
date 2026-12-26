# HackerRank: Bear and Steady Gene

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'steadyGene' function below.
#
# The function is expected to return an INTEGER.
# The function accepts STRING gene as parameter.
#

def steadyGene(gene):
    n = len(gene)
    q = n // 4
    cnt = {c: gene.count(c) for c in 'ACGT'}
    if all(v == q for v in cnt.values()):
        return 0
    best = n
    i = 0
    for j in range(n):
        cnt[gene[j]] -= 1
        while i <= j and max(cnt.values()) <= q:
            best = min(best, j - i + 1)
            cnt[gene[i]] += 1
            i += 1
    return best

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    gene = input()

    result = steadyGene(gene)

    fptr.write(str(result) + '\n')

    fptr.close()
