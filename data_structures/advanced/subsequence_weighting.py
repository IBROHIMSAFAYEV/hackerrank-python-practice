# HackerRank: Subsequence Weighting

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_left
def solve(a, w):
    keys = []
    best = []  # best[i] = max weight of a subsequence ending at value keys[i]; strictly increasing
    for x, y in zip(a, w):
        i = bisect_left(keys, x)
        v = y + (best[i-1] if i else 0)
        j = i
        while j < len(keys) and best[j] <= v:
            j += 1
        if j == i:
            if i < len(keys) and keys[i] == x:
                continue
            keys.insert(i, x)
            best.insert(i, v)
        else:
            keys[i:j] = [x]
            best[i:j] = [v]
    return best[-1]
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    r = []
    for _ in range(d[0]):
        n = d[p]
        r.append(solve(d[p+1:p+1+n], d[p+1+n:p+1+2*n]))
        p += 1 + 2*n
    OUT(chr(10).join(map(str, r)))
main()
