# HackerRank: Huarongdao

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m, K, Q = data[:4]
    w = m + 1
    # bit (i + 1) * w + j <-> cell (i, j); column m is a wall
    rows = [''.join(map(str, data[4 + i * m:4 + i * m + m]))[::-1] for i in range(n)]
    free = 0
    for i in range(n - 1, -1, -1):
        free = free << w | int(rows[i], 2)
    free <<= w
    steps = (-w, 1, w, -1)          # opposite of a is a ^ 2

    def shift(x, d):
        return x << d if d >= 0 else x >> -d

    near = [free & shift(free, -d) for d in steps]   # cells whose side a is free
    # around[o] = cells c with c + o free
    around = {}

    def at(o):
        if o not in around:
            around[o] = shift(free, -o)
        return around[o]

    # trans[a] = list of (b, cost, mask): with the hole on side a of c the
    # block can go from c to its side b, arriving after `cost` seconds
    trans = [[] for _ in range(4)]
    for a in range(4):
        todo = [near[a] & near[b] if b != a else 0 for b in range(4)]
        seen = {steps[a]: near[a]}
        front = {steps[a]: near[a]}
        for t in range(1, K):
            new = {}
            for o, cells in front.items():
                for d in steps:
                    v = o + d
                    if v:
                        x = cells & at(v)
                        if x:
                            old = seen.get(v, 0)
                            x &= ~old
                            if x:
                                seen[v] = old | x
                                new[v] = new.get(v, 0) | x
            front = new
            for b in range(4):
                if todo[b]:
                    x = new.get(steps[b], 0) & todo[b]
                    if x:
                        trans[a].append((b, t + 1, x))
                        todo[b] ^= x
            if not any(todo):
                break
        for b in range(4):
            if todo[b]:
                trans[a].append((b, K + 1, todo[b]))
    comp = {}

    def flood(s):
        x = 1 << s
        reach = front = x
        while front:
            front = (front << 1 | front >> 1 | front << w | front >> w) & free & ~reach
            reach |= front
        return reach
    label = {}

    def hole(e, s):
        """seconds to bring the hole from e to every side of s"""
        res = [K if near[a] >> s & 1 else -1 for a in range(4)]
        reach = front = 1 << e
        board = free & ~(1 << s)
        for t in range(K):
            for a in range(4):
                if res[a] == K and front >> (s + steps[a]) & 1:
                    res[a] = t
            front = (front << 1 | front >> 1 | front << w | front >> w) & board & ~reach
            if not front:
                break
            reach |= front
        return res

    size = K + 2
    out = []
    floods = []
    p = 4 + n * m
    for _ in range(Q):
        ex, ey, sx, sy, tx, ty = data[p:p + 6]
        p += 6
        e, s, t = ex * w + ey - 1, sx * w + sy - 1, tx * w + ty - 1
        if s == t:
            out.append(0)
            continue
        for x in floods:
            if x >> s & 1:
                break
        else:
            x = flood(s)
            floods.append(x)
        if not x >> t & 1:
            out.append(-1)
            continue
        goal = 1 << t
        # pend[time % size][b] = blocks leaving their cell through side b
        pend = [[0] * 4 for _ in range(size)]
        for a, x in enumerate(hole(e, s)):
            if x >= 0:
                pend[(x + 1) % size][a] |= 1 << s
        left = [free] * 4           # unvisited, by side of the hole
        now = 0
        while True:
            now += 1
            cur = pend[now % size]
            for b in range(4):
                x = cur[b]
                if x:
                    cur[b] = 0
                    d = steps[b]
                    a = b ^ 2
                    x = (x << d if d > 0 else x >> -d) & left[a]
                    if x:
                        if x & goal:
                            break
                        left[a] ^= x
                        for c, cost, mask in trans[a]:
                            y = x & mask
                            if y:
                                pend[(now + cost) % size][c] |= y
            else:
                continue
            break
        out.append(now)
    print('\n'.join(map(str, out)))


main()
