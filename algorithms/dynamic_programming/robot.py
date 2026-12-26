# HackerRank: Robot

import sys, os
from bisect import bisect_left
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    V = d[1:2 * n + 1:2]
    P = d[2:2 * n + 1:2]
    # cost[i] = least total V given up from i on, when the battery is recharged at i
    # stack: indices decreasing (stored negated, so increasing), costs increasing towards the bottom
    INF = 1 << 60
    keys = [-(n - 1)]
    cs = [0]
    c = 0
    for i in range(n - 2, -1, -1):
        p = P[i]
        c = INF
        if p:
            j = bisect_left(keys, -(i + p))
            if j < len(keys):
                c = cs[j] + V[i]
        while cs and cs[-1] >= c:
            cs.pop()
            keys.pop()
        keys.append(-i)
        cs.append(c)
    return sum(V) - c
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
