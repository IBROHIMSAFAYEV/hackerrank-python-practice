# HackerRank: Square-Ten Tree

import sys
from decimal import Decimal, getcontext, MAX_EMAX, MIN_EMIN

def main():
    L, R = sys.stdin.read().split()
    ctx = getcontext()
    ctx.prec = max(len(L), len(R)) + 10
    ctx.Emax = MAX_EMAX
    ctx.Emin = MIN_EMIN
    a = format(Decimal(L) - 1, 'f')
    b = R
    n = max(len(a), len(b))
    a = a.zfill(n)
    b = b.zfill(n)
    # digit chunks per level: [0,1), [1,2), [2,4), [4,8), ...
    chunks = []
    lo, hi = 0, 1
    while lo < n:
        chunks.append((a[max(0, n - hi):n - lo], b[max(0, n - hi):n - lo], hi - lo))
        lo, hi = hi, hi * 2
    top = max(i for i, c in enumerate(chunks) if c[0] != c[1])
    seq = []
    carry = 0
    for i in range(top):
        v = Decimal(chunks[i][0]) + carry
        if v:
            seq.append((i, Decimal((0, (1,), chunks[i][2])) - v))
            carry = 1
        else:
            carry = 0
    seq.append((top, Decimal(chunks[top][1]) - Decimal(chunks[top][0]) - carry))
    for i in range(top - 1, -1, -1):
        seq.append((i, Decimal(chunks[i][1])))
    res = []
    for lev, c in seq:
        if not c:
            continue
        if res and res[-1][0] == lev:
            res[-1][1] += c
        else:
            res.append([lev, c])
    print(len(res))
    for lev, c in res:
        print(lev, format(c, 'f'))

main()
