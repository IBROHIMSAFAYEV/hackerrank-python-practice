# HackerRank: Clique

import sys


def turan(n, r):
    # most edges a graph on n nodes can have with no clique above size r
    q, s = divmod(n, r)
    return (n * n - s * (q + 1) ** 2 - (r - s) * q * q) // 2


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    for i in range(data[0]):
        n, m = data[1 + 2 * i], data[2 + 2 * i]
        # n + 1 is only reached when m exceeds n(n-1)/2
        lo, hi = 1, n + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if turan(n, mid) >= m:
                hi = mid
            else:
                lo = mid + 1
        print(lo)


main()
