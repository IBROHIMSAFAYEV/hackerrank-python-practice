# HackerRank: Nikita and the Game

from bisect import bisect_left
from itertools import accumulate

def go(l, r):
    if r - l < 2:
        return 0
    s = p[r] - p[l]
    if s == 0:
        return r - l - 1
    if s % 2:
        return 0
    h = p[l] + s // 2
    m = bisect_left(p, h, l, r + 1)
    if p[m] != h:
        return 0
    return 1 + max(go(l, m), go(m, r))

for _ in range(int(input())):
    n = int(input())
    p = [0] + list(accumulate(map(int, input().split())))
    print(go(0, n))
