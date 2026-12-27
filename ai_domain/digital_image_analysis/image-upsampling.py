# HackerRank: Image Upsampling
# https://www.hackerrank.com/challenges/image-upsampling/problem

import sys
def main():
    data = sys.stdin.read().split("\n")
    r, c, k = map(int, data[0].split())
    R, C = map(int, data[1].split())
    g = [[tuple(map(int, p.split(","))) for p in l.split()] for l in data[2:2 + r]]
    xs = []
    for x in range(C):
        i = min(x // k, c - 1)
        xs.append((i, min(i + 1, c - 1), (x - i * k) / k))
    def wide(row):
        out = []
        for i, j, t in xs:
            a = row[i]
            b = row[j]
            if t == 0 or i == j:
                out.append(a)
            else:
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t))
        return out
    rows = [wide(q) for q in g]
    for y in range(R):
        i = min(y // k, r - 1)
        j = min(i + 1, r - 1)
        t = (y - i * k) / k
        print(" ".join(["%d,%d,%d" % (a[0] + (b[0] - a[0]) * t + .5, a[1] + (b[1] - a[1]) * t + .5, a[2] + (b[2] - a[2]) * t + .5) for a, b in zip(rows[i], rows[j])]))
main()
