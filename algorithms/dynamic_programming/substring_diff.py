# HackerRank: Substring Diff

from itertools import compress
from operator import ne, sub
for _ in range(int(input())):
    k, a, b = input().split()
    k = int(k)
    n = len(a)
    m = len(b)
    best = 0
    for s in range(-m + 1, n):
        i = max(s, 0)
        j = max(-s, 0)
        l = min(n - i, m - j)
        if l <= best:
            continue
        # positions of mismatches on this diagonal
        p = [-1]
        p.extend(compress(range(l), map(ne, a[i:i + l], b[j:j + l])))
        p.append(l)
        if len(p) - 2 <= k:
            best = l
        else:
            best = max(best, max(map(sub, p[k + 1:], p)) - 1)
    print(best)
