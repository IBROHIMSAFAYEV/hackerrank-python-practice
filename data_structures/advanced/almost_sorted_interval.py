# HackerRank: Almost sorted interval

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_right
def main():
    a = list(map(int, sys.stdin.buffer.read().split()))[1:]
    small = []
    big = []
    count = 0
    for i, v in enumerate(a):
        while small and a[small[-1]] > v:
            small.pop()
        small.append(i)
        while big and a[big[-1]] < v:
            big.pop()
        # starts whose minimum is themselves, after the last larger element
        count += len(small) - (bisect_right(small, big[-1]) if big else 0)
        big.append(i)
    OUT(count)
main()
