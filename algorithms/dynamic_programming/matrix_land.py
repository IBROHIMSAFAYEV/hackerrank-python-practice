# HackerRank: Matrix Land

import sys
from array import array

def main():
    inp = sys.stdin.buffer
    n, m = map(int, inp.readline().split())
    # compact arrays keep the memory low when a single row is huge
    big = m > 100000

    def new():
        return array('q', bytes(8 * m)) if big else [0] * m

    p = new()
    R = new()
    L = new()
    for _ in range(n):
        if big:
            a = array('q', map(int, inp.readline().split()))
        else:
            a = list(map(int, inp.readline().split()))
        # R[i], L[i]: best extra gain of extending to the right / left of i
        r = 0
        for i in range(m - 1, 0, -1):
            r += a[i]
            if r < 0:
                r = 0
            R[i - 1] = r
        q = new()
        l = 0
        b = -10**18
        i = 0
        for x, y, z in zip(a, p, R):
            L[i] = l
            t = y + l
            if t > b:
                b = t
            b += x
            q[i] = b + z
            i += 1
            l += x
            if l < 0:
                l = 0
        b = -10**18
        for i in range(m - 1, -1, -1):
            t = p[i] + R[i]
            if t > b:
                b = t
            b += a[i]
            t = b + L[i]
            if t > q[i]:
                q[i] = t
        p = q
    print(max(p))

main()
