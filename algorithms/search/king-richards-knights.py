# HackerRank: King Richard's Knights

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, s = data[0], data[1]
    cmd = [data[i:i + 3] for i in range(2, 2 + 3 * s, 3)]
    # T[k] maps an initial position (r, c) to its position after k commands
    t = (1, 0, 0, 0, 1, 0)
    T = [t]
    for a, b, d in cmd:
        t = (t[3], t[4], t[5] + a - b, -t[0], -t[1], a + b + d - t[2])
        T.append(t)
    out = []
    for w in data[3 + 3 * s:]:
        r, c = w // n + 1, w % n + 1
        lo, hi = 0, s
        while lo < hi:
            mid = (lo + hi) // 2
            p, q, u, x, y, v = T[mid]
            a, b, d = cmd[mid]
            if 0 <= p * r + q * c + u - a <= d and 0 <= x * r + y * c + v - b <= d:
                lo = mid + 1
            else:
                hi = mid
        p, q, u, x, y, v = T[lo]
        out.append('%d %d' % (p * r + q * c + u, x * r + y * c + v))
    print(*out, sep=chr(10))

main()
