# HackerRank: Cube Summation

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def main():
    I = sys.stdin.readline
    out = []
    for _ in range(int(I())):
        n, m = map(int, I().split())
        cells = {}
        for _ in range(m):
            q = I().split()
            v = list(map(int, q[1:]))
            if q[0] == 'UPDATE':
                cells[v[0], v[1], v[2]] = v[3]
            else:
                a, b, c, d, e, f = v
                out.append(sum([w for (x, y, z), w in cells.items() if a <= x <= d and b <= y <= e and c <= z <= f]))
    OUT(chr(10).join(map(str, out)))
main()
