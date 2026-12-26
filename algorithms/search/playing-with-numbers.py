# HackerRank: Absolute Element Sums

import sys
from bisect import bisect_left
from itertools import accumulate

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = sorted(data[1:n + 1])
    pre = [0] + list(accumulate(a))
    total = pre[n]
    memo = {}
    out = []
    for shift in accumulate(data[n + 2:]):
        if shift not in memo:
            i = bisect_left(a, -shift)
            memo[shift] = total - 2 * pre[i] + shift * (n - 2 * i)
        out.append(memo[shift])
    print(*out, sep=chr(10))

main()
