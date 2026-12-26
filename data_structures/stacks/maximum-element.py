# HackerRank: Maximum Element
#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'getMax' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts STRING_ARRAY operations as parameter.
#

def getMax(operations):
    st = []
    res = []
    for op in operations:
        if op[0] == '1':
            x = int(op.split()[1])
            st.append(x if not st or x > st[-1] else st[-1])
        elif op[0] == '2':
            st.pop()
        else:
            res.append(st[-1])
    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    ops = []

    for _ in range(n):
        ops_item = input()
        ops.append(ops_item)

    res = getMax(ops)

    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')

    fptr.close()
