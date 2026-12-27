# HackerRank: The Matchstick Experiment
# https://www.hackerrank.com/challenges/matchstick-experiment/problem

import sys
def cls(R, a, b):
    # (count, border sides) for the positions of an extent; R = number of positions
    if R <= 0: return ()
    if R == 1: return ((1, a + b),)
    return ((1, a), (1, b), (R - 2, 0))
def main():
    d = sys.stdin.read().split()
    out = []
    memo = {}
    # h, w, sides, top, bottom, left, right, multiplicity, internal edges
    shapes = ((1, 1, 4, 1, 1, 1, 1, 1, 0), (1, 2, 6, 2, 2, 1, 1, 1, 1), (2, 1, 6, 1, 1, 2, 2, 1, 1),
              (1, 3, 8, 3, 3, 1, 1, 1, 2), (3, 1, 8, 1, 1, 3, 3, 1, 2), (2, 2, 8, 2, 1, 2, 1, 4, 2))
    for i in range(int(d[0])):
        n = int(d[1 + 3 * i]); m = int(d[2 + 3 * i]); ps = d[3 + 3 * i]
        if ps not in memo:
            p = float(ps)
            memo[ps] = ([(1 - p) ** e for e in range(9)], [1, p, p * p])
        z, pp = memo[ps]
        t = 0.0
        for h, w, S, a, b, l, r, mul, e in shapes:
            if n < h or m < w: continue
            cc = cls(m - w + 1, l, r)
            q = 0.0
            for c1, k1 in cls(n - h + 1, a, b):
                for c2, k2 in cc:
                    q += c1 * c2 * z[S - k1 - k2]
            t += q * mul * pp[e]
        out.append("%.12f" % (t / (n * m)))
    print("\n".join(out))
main()
