# HackerRank: Simplified Chess Engine II

import sys

def build():
    kn = [0] * 16
    wp = [0] * 16
    bp = [0] * 16
    rays_r = []
    rays_b = []
    for s in range(16):
        x, y = divmod(s, 4)
        for a, b in ((1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)):
            if 0 <= x + a < 4 and 0 <= y + b < 4:
                kn[s] |= 1 << (x + a) * 4 + y + b
        for b in (-1, 1):
            if 0 <= y + b < 4:
                if x < 3:
                    wp[s] |= 1 << (x + 1) * 4 + y + b
                if x > 0:
                    bp[s] |= 1 << (x - 1) * 4 + y + b
        for dirs, out in ((((0, 1), (0, -1), (1, 0), (-1, 0)), rays_r), (((1, 1), (1, -1), (-1, 1), (-1, -1)), rays_b)):
            rs = []
            for a, b in dirs:
                ray = []
                i, j = x + a, y + b
                while 0 <= i < 4 and 0 <= j < 4:
                    ray.append(1 << i * 4 + j)
                    i += a
                    j += b
                rs.append(ray)
            out.append(rs)
    return kn, wp, bp, rays_r, rays_b

KN, WP, BP, RAYR, RAYB = build()

class Slide(dict):
    def __init__(self, rays):
        self.rays = rays
    def __missing__(self, occ):
        m = 0
        for ray in self.rays:
            for b in ray:
                m |= b
                if occ & b:
                    break
        self[occ] = m
        return m

RA = {1 << s: Slide(RAYR[s]) for s in range(16)}
BA = {1 << s: Slide(RAYB[s]) for s in range(16)}
KA = {1 << s: KN[s] for s in range(16)}
PA = ({1 << s: WP[s] for s in range(16)}, {1 << s: BP[s] for s in range(16)})
BITS = [[1 << i for i in range(16) if m >> i & 1] for m in range(65536)]

# a side is (queen, rooks, bishops, knights, pawns) as bitmasks
def moves(own, opp, side):
    q, r, b, n, p = own
    mine = q | r | b | n | p
    theirs = opp[0] | opp[1] | opp[2] | opp[3] | opp[4]
    occ = mine | theirs
    free = ~mine
    for t in BITS[(RA[q][occ] | BA[q][occ]) & free]:
        yield (t, r, b, n, p), t & theirs
    for s in BITS[n]:
        rest = n ^ s
        for t in BITS[KA[s] & free]:
            yield (q, r, b, rest | t, p), t & theirs
    for s in BITS[b]:
        rest = b ^ s
        for t in BITS[BA[s][occ] & free]:
            yield (q, r, rest | t, n, p), t & theirs
    for s in BITS[r]:
        rest = r ^ s
        for t in BITS[RA[s][occ] & free]:
            yield (q, rest | t, b, n, p), t & theirs
    for s in BITS[p]:
        rest = p ^ s
        f = (s << 4 if side == 0 else s >> 4) & 65535 & ~occ
        for t in BITS[PA[side][s] & theirs | f]:
            if t & 0xF00F:
                yield (q, r, b, n | t, rest), t & theirs
                yield (q, r | t, b, n, rest), t & theirs
                yield (q, r, b | t, n, rest), t & theirs
            else:
                yield (q, r, b, n, rest | t), t & theirs

def attacked(sq, opp, mine, side):
    # is square sq (occupied by the other side, mask mine) attacked by opp, who plays as side
    q, r, b, n, p = opp
    occ = mine | q | r | b | n | p
    return RA[sq][occ] & (q | r) or BA[sq][occ] & (q | b) or KA[sq] & n or PA[1 - side][sq] & p

def strike(side, t):
    return tuple([x & ~t for x in side]) if t else side

memo = {}

def win(w, b, d):
    if attacked(b[0], w, b[0] | b[1] | b[2] | b[3] | b[4], 0):
        return True
    if d < 3:
        return False
    key = (w, b, d)
    res = memo.get(key)
    if res is not None:
        return res
    res = False
    for w1, t in moves(w, b, 0):
        b1 = strike(b, t)
        wm = w1[0] | w1[1] | w1[2] | w1[3] | w1[4]
        if attacked(w1[0], b1, wm, 1):
            continue
        ok = True
        if d < 5:
            q, r, bi, n, p = w1
            for b2, t2 in moves(b1, w1, 1):
                sq = b2[0]
                k = ~t2
                occ = (wm | sq | b2[1] | b2[2] | b2[3] | b2[4])
                if not (RA[sq][occ] & (q | r) & k or BA[sq][occ] & (q | bi) & k or KA[sq] & n & k or PA[1][sq] & p & k):
                    ok = False
                    break
        else:
            for b2, t2 in moves(b1, w1, 1):
                if not win(strike(w1, t2), b2, d - 2):
                    ok = False
                    break
        if ok:
            res = True
            break
    memo[key] = res
    return res

def main():
    data = sys.stdin.read().split()
    p = 1
    for _ in range(int(data[0])):
        w, b, m = int(data[p]), int(data[p + 1]), int(data[p + 2])
        p += 3
        sides = [[0] * 5, [0] * 5]
        for i in range(w + b):
            t, c, r = data[p:p + 3]
            p += 3
            sides[i >= w]['QRBNP'.index(t)] |= 1 << (int(r) - 1) * 4 + ord(c) - 65
        memo.clear()
        print('YES' if any(win(tuple(sides[0]), tuple(sides[1]), d) for d in range(1, m + 1, 2)) else 'NO')

main()
