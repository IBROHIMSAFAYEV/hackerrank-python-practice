# HackerRank: XOR key

import os, sys
from bisect import bisect_left
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    out = []
    for _ in range(data[0]):
        n, q = data[pos], data[pos + 1]
        pos += 2
        B = 16
        node = [[] for _ in range(1 << (B + 1))]
        for i in range(n):
            v = data[pos + i] | 1 << B
            while v:
                node[v].append(i)
                v >>= 1
        pos += n
        for z in range(pos, pos + 3 * q, 3):
            a, l, r = data[z], data[z + 1] - 1, data[z + 2]
            cur = 1
            for b in range(B - 1, -1, -1):
                cur = cur * 2 + (1 - (a >> b & 1))
                p = node[cur]
                i = bisect_left(p, l)
                if i == len(p) or p[i] >= r:
                    cur ^= 1
            out.append(cur ^ (1 << B) ^ a)
        pos += 3 * q
    print('\n'.join(map(str, out)), file=open(os.environ['OUTPUT_PATH'], 'w'))
main()
