# HackerRank: Sherlock and Geometry
# https://www.hackerrank.com/challenges/sherlock-and-geometry/problem

import sys
d = list(map(int, sys.stdin.read().split()))
p = 1
def touches(a, b, r2):
    # is the distance from the origin to segment ab <= r
    dx = b[0] - a[0]; dy = b[1] - a[1]
    L = dx * dx + dy * dy
    t = -(a[0] * dx + a[1] * dy)
    if t <= 0:
        return a[0] ** 2 + a[1] ** 2 <= r2
    if t >= L:
        return b[0] ** 2 + b[1] ** 2 <= r2
    c = a[0] * b[1] - a[1] * b[0]
    return c * c <= r2 * L
for _ in range(d[0]):
    x, y, r = d[p:p + 3]
    v = [(d[p + 3 + 2 * i] - x, d[p + 4 + 2 * i] - y) for i in range(3)]
    p += 9
    r2 = r * r
    near = any(touches(v[i], v[(i + 1) % 3], r2) for i in range(3))
    far = max(a * a + b * b for a, b in v) >= r2
    print("YES" if near and far else "NO")
