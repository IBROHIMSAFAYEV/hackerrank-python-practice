# HackerRank: Count Triangles
# https://www.hackerrank.com/challenges/count-triangles/problem

import sys
from collections import defaultdict
def main():
    d = sys.stdin.read().split()
    out = []
    for t in range(int(d[0])):
        n = int(d[1 + 2 * t]); s = d[2 + 2 * t]
        b = [i for i, c in enumerate(s) if c == '0']
        cnt = defaultdict(int)
        k = len(b)
        for i in range(k):
            for j in range(i + 1, k):
                u = b[j] - b[i]
                for w in b[j + 1:]:
                    v = w - b[j]; z = n - u - v
                    if u <= v:
                        if v <= z: key = (u, v)
                        elif u <= z: key = (u, z)
                        else: key = (z, u)
                    else:
                        if u <= z: key = (v, u)
                        elif v <= z: key = (v, z)
                        else: key = (z, v)
                    cnt[key] += 1
        def full(a, c):
            e = n - a - c
            if a == c == e: return n // 3
            if a == c or c == e: return n
            return 2 * n
        eq = 1 if n % 3 == 0 else 0
        iso = (n - 1) // 2 - eq
        sca = (n * (n - 1) * (n - 2) // 6 - iso * n - eq * (n // 3)) // (2 * n)
        c2 = lambda v: v * (v - 1) // 2
        ans = sca * c2(2 * n) + iso * c2(n) + eq * c2(n // 3)
        for (a, c), v in cnt.items():
            f = full(a, c)
            ans += c2(f - v) - c2(f)
        # different shapes having equal area
        pairs = []
        def add(p, q):
            p = sorted(p); q = sorted(q)
            if p != q and p[0] > 0 and q[0] > 0:
                pairs.append((p[0], p[1], q[0], q[1]))
        if n % 4 == 0:
            for x in range(1, n // 8 + 1):
                add((x, n // 2 - 2 * x, n // 2 + x), (2 * x, n // 4 - x, 3 * n // 4 - x))
        if n % 30 == 0:
            m = n // 30
            add((m, 11 * m, 18 * m), (2 * m, 6 * m, 22 * m))
            add((4 * m, 12 * m, 14 * m), (6 * m, 7 * m, 17 * m))
        if n % 24 == 0:
            m = n // 24
            add((3 * m, 6 * m, 15 * m), (2 * m, 10 * m, 12 * m))
        for a, c, e, g in pairs:
            ans += (full(a, c) - cnt.get((a, c), 0)) * (full(e, g) - cnt.get((e, g), 0))
        out.append(ans)
    print("\n".join(map(str, out)))
main()
