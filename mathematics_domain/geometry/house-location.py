# HackerRank: House Location
# https://www.hackerrank.com/challenges/house-location/problem

import sys
from fractions import Fraction as Fr
from math import sqrt
d = list(map(int, sys.stdin.read().split()))
a, b = d[:2]
K, B, J, T = [(d[2 + 2 * i], d[3 + 2 * i]) for i in range(4)]
def circ(P, Q, a):  # |X-P| = a|X-Q|
    m = a * a - 1
    return (Fr(a * a * Q[0] - P[0], m), Fr(a * a * Q[1] - P[1], m),
            Fr(a * a * ((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2), m * m))
def out(x, y):
    s = []
    for v in (x, y):
        t = "%.2f" % v
        if t == "-0.00":
            t = "0.00"
        s.append(t)
    print(*s)
x1, y1, r1 = circ(K, B, a)
x2, y2, r2 = circ(J, T, b)
dx = x2 - x1; dy = y2 - y1
D = dx * dx + dy * dy
if D == 0:
    if r1 == r2:
        out(float(x1) - sqrt(r1), float(y1))
    else:
        print("Impossible!")
else:
    A = D + r1 - r2
    disc = 4 * D * r1 - A * A
    if disc < 0:
        print("Impossible!")
    else:
        h = sqrt(disc / (4 * D * D))
        bx = float(x1 + dx * A / (2 * D)); by = float(y1 + dy * A / (2 * D))
        # points (bx - s*h*dy, by + s*h*dx), choose min x then min y
        if dy > 0:
            s = 1
        elif dy < 0:
            s = -1
        else:
            s = -1 if dx > 0 else 1
        out(bx - s * h * float(dy), by + s * h * float(dx))
