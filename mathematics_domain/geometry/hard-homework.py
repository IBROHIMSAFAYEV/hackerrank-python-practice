# HackerRank: Hard Homework
# https://www.hackerrank.com/challenges/hard-homework/problem

from math import sin, cos
def main():
    n = int(input())
    best = -4.0
    # mx/mn: extreme cos((x-y)/2) for the parity of m = x+y; (px, pn) is the other parity
    mx, mn, px, pn = -2.0, 2.0, -2.0, 2.0
    for m in range(2, n):
        c = cos((m - 2) * 0.5)
        if c > mx: mx = c
        if c < mn: mn = c
        s = 2 * sin(m * 0.5)
        v = (s * mx if s > 0 else s * mn) + sin(n - m)
        if v > best: best = v
        mx, mn, px, pn = px, pn, mx, mn
    print("%.9f" % best)
main()
