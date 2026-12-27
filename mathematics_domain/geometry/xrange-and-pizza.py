# HackerRank: Xrange's Pancakes
# https://www.hackerrank.com/challenges/xrange-and-pizza/problem

import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[0], d[1]
    s, r = 1, 0
    for t, k in zip(d[2:2+2*m:2], d[3:3+2*m:2]):
        if t == 1:
            r += k
        else:
            s = -s
            r = k - r
    print(*((1, -r % n) if s == 1 else (2, r % n)))
main()
