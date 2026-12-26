# HackerRank: Beautiful Strings

import os
def solve(s):
    # p1, p2: distinct strings after removing 1 or 2 characters from the prefix
    p1 = p2 = old1 = 0
    a = b = ''
    for c in s:
        if c == b:
            n1 = p1
            n2 = p2 + p1 - old1
        else:
            n1 = p1 + 1
            n2 = p2 + p1 - (c == a)
        old1, p1, p2 = p1, n1, n2
        a, b = b, c
    return p2
print(solve(input().strip()), file=open(os.environ['OUTPUT_PATH'], 'w'))
