# HackerRank: HackerX

import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    pts = []
    for i in range(1, 1 + 2 * n, 2):
        t, f = data[i], data[i + 1]
        pts.append((t - f, t + f))
    pts.sort()
    # One hackerX covers a chain (both coordinates non-decreasing), so the
    # answer is the longest strictly decreasing run of second coordinates.
    tails = []
    for _, y in pts:
        j = bisect_right(tails, -y - 1)
        if j == len(tails):
            tails.append(-y)
        else:
            tails[j] = -y
    print(len(tails))


main()
