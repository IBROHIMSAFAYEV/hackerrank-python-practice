# HackerRank: Hard Disk Drives

import sys, os
from itertools import accumulate
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[0], d[1]
    p = sorted(zip(d[2:2 * n + 2:2], d[3:2 * n + 2:2]), key=sum)
    vals = [x for t in p for x in t]
    N = 2 * n
    rk = [0] * N
    for r, i in enumerate(sorted(range(N), key=vals.__getitem__)):
        rk[i] = r
    pre = [0] + list(accumulate(vals))
    bits = N.bit_length()
    LV = []
    cur = list(zip(rk, vals))
    for b in range(bits - 1, -1, -1):
        zs = [1 - (t[0] >> b & 1) for t in cur]
        Z = [0] + list(accumulate(zs))
        S = [0] + list(accumulate([t[1] if z else 0 for t, z in zip(cur, zs)]))
        LV.append((Z, S, Z[-1]))
        cur = [t for t, z in zip(cur, zs) if z] + [t for t, z in zip(cur, zs) if not z]
    last = [t[1] for t in cur]
    BIG = 1 << 60
    def cost(i, j):
        if i >= j:
            return BIG * (1 + i - j)
        l = 2 * i
        r = 2 * j
        q = j - i
        s = 0
        tot = pre[r] - pre[l]
        for Z, S, nz in LV:
            zl = Z[l]
            zr = Z[r]
            c = zr - zl
            if q >= c:
                s += S[r] - S[l]
                q -= c
                if not q:
                    break
                l += nz - zl
                r += nz - zr
            else:
                l = zl
                r = zr
        if q:
            s += last[l]
        return tot - 2 * s
    dp = [0] + [cost(0, j) for j in range(1, n + 1)]
    def smawk(rows, cols, res):
        if not rows:
            return
        st = []
        vs = []   # value of st[t] in row rows[t]
        R = len(rows)
        for c in cols:
            while st:
                t = len(st) - 1
                if dp[c] + cost(c, rows[t]) < vs[t]:
                    st.pop()
                    vs.pop()
                else:
                    break
            if len(st) < R:
                vs.append(dp[c] + cost(c, rows[len(st)]))
                st.append(c)
        smawk(rows[1::2], st, res)
        i = 0
        for t in range(0, R, 2):
            row = rows[t]
            e = res[rows[t + 1]][1] if t + 1 < R else st[-1]
            b = BIG * BIG
            a = -1
            while True:
                c = st[i]
                v = dp[c] + cost(c, row)
                if v < b:
                    b = v
                    a = c
                if c == e:
                    break
                i += 1
            res[row] = (b, a)
    for layer in range(2, k):
        res = {}
        smawk(list(range(layer, n + 1)), list(range(layer - 1, n)), res)
        nd = dp[:]
        for j, v in res.items():
            nd[j] = v[0]
        dp = nd
    return min(dp[i] + cost(i, n) for i in range(n))
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
