# HackerRank: New Year Present

from collections import Counter
from math import comb
def main():
    n = int(input())
    l = sorted(map(int, input().split()))
    c = Counter(l)
    top = max([v for v in c if c[v] > 1], default=0)
    three = [v for v in sorted(c) if c[v] > 2]
    tri = [0] * len(three)
    pair = [0] * (top + 1)
    l = [v for v in l if v < top]
    lo = 0
    for i, x in enumerate(l):
        while lo < len(three) and three[lo] <= x: lo += 1
        for t in range(lo, len(three)): tri[t] += pair[three[t] - x]
        for y in l[:i]:
            y += x
            if y > top: break
            pair[y] += 1
    r = sum(comb(c[v], 3) * w for v, w in zip(three, tri))
    ks = sorted(c)
    for v in ks:
        if c[v] < 2 or not pair[v]: continue
        sq = same = 0
        for x in ks:
            y = v - x
            if x > y: break
            if y in c:
                if x == y: w, s = comb(c[x], 2), comb(c[x], 4)
                else: w, s = c[x] * c[y], comb(c[x], 2) * comb(c[y], 2)
                sq += w * w
                same += s
        r += comb(c[v], 2) * ((pair[v] ** 2 - sq) // 2 + same)
    print(r)
main()
