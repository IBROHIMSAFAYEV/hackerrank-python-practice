# HackerRank: Consecutive Subsequences
# https://www.hackerrank.com/challenges/consecutive-subsequences/problem

import sys
from itertools import accumulate
from collections import Counter
r = sys.stdin
buf = []
def take(n):
    global buf
    while len(buf) < n:
        l = r.readline()
        if not l:
            break
        buf += l.split()
    a = buf[:n]
    buf = buf[n:]
    return a
for _ in range(int(take(1)[0])):
    n, k = map(int, take(2))
    c = Counter([x % k for x in accumulate(map(int, take(n)))])
    c[0] += 1
    print(sum(v*(v-1)//2 for v in c.values()))
