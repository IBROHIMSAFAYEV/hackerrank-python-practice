# HackerRank: Isosceles Triangles
# https://www.hackerrank.com/challenges/isosceles-triangles/problem

import sys
def c2(v):
    return v * (v - 1) // 2
def main():
    d = sys.stdin.read().split()
    for t in range(1, int(d[0]) + 1):
        s = d[t]; n = len(s)
        o = s.count('1')
        if n & 1:
            e = 3 * (c2(o) + c2(n - o))
        else:
            h = n // 2
            a = s[::2].count('1'); b = o - a
            same = c2(a) + c2(h - a) + c2(b) + c2(h - b)
            diff = a * b + (h - a) * (h - b)
            opp = sum(1 for x, y in zip(s[:h], s[h:]) if x == y)
            e = 4 * same + 2 * diff - 2 * opp
        r = (e - n * ((n - 1) // 2)) // 2
        if n % 3 == 0:
            k = n // 3
            r -= 2 * sum(1 for x, y, z in zip(s[:k], s[k:2 * k], s[2 * k:]) if x == y == z)
        print("Case %d: %d" % (t, r))
main()
