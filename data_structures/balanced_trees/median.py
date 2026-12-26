# HackerRank: Median Updates
import sys
from bisect import bisect_left, insort

data = sys.stdin.read().split()
s = []
out = []
for i in range(1, 2 * int(data[0]) + 1, 2):
    v = int(data[i + 1])
    if data[i] == 'a':
        insort(s, v)
    else:
        p = bisect_left(s, v)
        if p == len(s) or s[p] != v:
            out.append('Wrong!')
            continue
        del s[p]
        if not s:
            out.append('Wrong!')
            continue
    m = len(s)
    t = s[m // 2] + s[(m - 1) // 2]
    out.append(str(t // 2 if t % 2 == 0 else t / 2))
print('\n'.join(out))
