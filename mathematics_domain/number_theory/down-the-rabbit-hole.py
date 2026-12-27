# HackerRank: Down the Rabbit Hole
# https://www.hackerrank.com/challenges/down-the-rabbit-hole/problem

import sys
def main():
    M = 10 ** 9 + 7
    data = sys.stdin.read().split()
    memo = {}
    def rat(s):
        if '/' in s:
            a, b = s.split('/')
            return int(a) * pow(int(b), M - 2, M) % M
        return int(s) % M
    pos = 1
    out = []
    for _ in range(int(data[0])):
        n = int(data[pos])
        K = int(data[pos + 1])
        x = rat(data[pos + 2])
        y = rat(data[pos + 3])
        pos += 4
        # matrix [[a,b],[c,d]] over F_p(i), conj flag
        ar = dr = 1
        ai = br = bi = cr = ci = di = 0
        fl = 0
        for _ in range(n):
            o = data[pos]
            if o == 'S':
                c = rat(data[pos + 1])
                pos += 2
                ar = ar * c % M; ai = ai * c % M; br = br * c % M; bi = bi * c % M
            elif o == 'T':
                u = rat(data[pos + 1]); v = rat(data[pos + 2])
                pos += 3
                ar, ai = (ar + u * cr - v * ci) % M, (ai + u * ci + v * cr) % M
                br, bi = (br + u * dr - v * di) % M, (bi + u * di + v * dr) % M
            elif o == 'R':
                u = rat(data[pos + 1]); v = -rat(data[pos + 2])
                pos += 3
                ar, ai = (u * ar - v * ai) % M, (u * ai + v * ar) % M
                br, bi = (u * br - v * bi) % M, (u * bi + v * br) % M
            else:
                ai = -ai; bi = -bi; ci = -ci; di = -di
                fl ^= 1
                if o == 'F':
                    if data[pos + 1] == 'Y':
                        ar = -ar; ai = -ai; br = -br; bi = -bi
                    pos += 2
                else:
                    ar, ai, br, bi, cr, ci, dr, di = cr, ci, dr, di, ar, ai, br, bi
                    pos += 1
        ar %= M; ai %= M; br %= M; bi %= M; cr %= M; ci %= M; dr %= M; di %= M
        e = K
        A = (ar, ai, br, bi, cr, ci, dr, di)
        if fl:
            e = K // 2
            j = -1
            ar, ai, br, bi, cr, ci, dr, di = (
                (A[0] * ar + A[1] * ai + A[2] * cr + A[3] * ci) % M,
                (A[1] * ar - A[0] * ai + A[3] * cr - A[2] * ci) % M,
                (A[0] * br + A[1] * bi + A[2] * dr + A[3] * di) % M,
                (A[1] * br - A[0] * bi + A[3] * dr - A[2] * di) % M,
                (A[4] * ar + A[5] * ai + A[6] * cr + A[7] * ci) % M,
                (A[5] * ar - A[4] * ai + A[7] * cr - A[6] * ci) % M,
                (A[4] * br + A[5] * bi + A[6] * dr + A[7] * di) % M,
                (A[5] * br - A[4] * bi + A[7] * dr - A[6] * di) % M)
        ur, ui, vr, vi = x, y, 1, 0
        while e:
            if e & 1:
                ur, ui, vr, vi = (
                    (ar * ur - ai * ui + br * vr - bi * vi) % M,
                    (ar * ui + ai * ur + br * vi + bi * vr) % M,
                    (cr * ur - ci * ui + dr * vr - di * vi) % M,
                    (cr * ui + ci * ur + dr * vi + di * vr) % M)
            e >>= 1
            if e:
                pr = (br * cr - bi * ci) % M
                pi = (br * ci + bi * cr) % M
                tr = (ar + dr) % M
                ti = (ai + di) % M
                ar, ai, br, bi, cr, ci, dr, di = (
                    (ar * ar - ai * ai + pr) % M,
                    (2 * ar * ai + pi) % M,
                    (br * tr - bi * ti) % M,
                    (br * ti + bi * tr) % M,
                    (cr * tr - ci * ti) % M,
                    (cr * ti + ci * tr) % M,
                    (dr * dr - di * di + pr) % M,
                    (2 * dr * di + pi) % M)
        if fl and K & 1:
            ui = -ui
            vi = -vi
            ar, ai, br, bi, cr, ci, dr, di = A
            ur, ui, vr, vi = (
                (ar * ur - ai * ui + br * vr - bi * vi) % M,
                (ar * ui + ai * ur + br * vi + bi * vr) % M,
                (cr * ur - ci * ui + dr * vr - di * vi) % M,
                (cr * ui + ci * ur + dr * vi + di * vr) % M)
        nm = (vr * vr + vi * vi) % M
        if nm == 0:
            out.append("WONDERLAND")
        else:
            iv = pow(nm, M - 2, M)
            out.append("%d %d" % ((ur * vr + ui * vi) % M * iv % M, (ui * vr - ur * vi) % M * iv % M))
    print("\n".join(out))
main()
