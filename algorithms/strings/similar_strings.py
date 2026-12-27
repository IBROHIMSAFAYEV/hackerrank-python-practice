# HackerRank: Similar Strings

import os, sys, random
from functools import cmp_to_key
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def enc_order(s, A):
    # sort suffixes of s (ints < A) by their "distance to previous occurrence" encoding.
    # returns order and lcp (lcp[i] = common length of order[i-1], order[i])
    n = len(s)
    P = 2147483647
    B = random.randrange(10 ** 8, 2 * 10 ** 9)
    pw = [1] * (n + 2)
    for i in range(n + 1):
        pw[i + 1] = pw[i] * B % P
    last = [-1] * A
    d = [0] * n
    H = [0] * (n + 1)      # sum d[k] * B^k
    for i in range(n):
        c = s[i]
        if last[c] >= 0:
            d[i] = i - last[c]
        last[c] = i
        H[i + 1] = (H[i] + d[i] * pw[i]) % P
    off = [None] * n       # offsets of first occurrences, then the suffix length
    cum = [None] * n       # hash contribution to be removed
    order = []
    nx = [n] * A
    for i in range(n - 1, -1, -1):
        c = s[i]
        if c in order:
            order.remove(c)
        order.insert(0, c)
        nx[c] = i
        o = []
        h = H[i]
        cu = [h]
        for x in order:
            k = nx[x]
            o.append(k - i)
            h += d[k] * pw[k]
            h %= P
            cu.append(h)
        o.append(n - i)
        off[i] = o
        cum[i] = cu
    def lcp_of(i, j):
        if i > j:
            i, j = j, i
        m = pw[j - i]
        oi = off[i]
        oj = off[j]
        ci = cum[i]
        cj = cum[j]
        # largest t such that the first t breakpoints agree and prefixes match
        lo = 1
        hi = len(oj) - 1      # last entry is the length; oj has at most as many letters
        if len(oi) - 1 < hi:
            hi = len(oi) - 1
        while lo < hi:
            t = (lo + hi + 1) >> 1
            L = oi[t - 1]
            if L == oj[t - 1] and (H[i + L] - ci[t - 1]) * m % P == (H[j + L] - cj[t - 1]) % P:
                lo = t
            else:
                hi = t - 1
        t = lo
        a = oi[t - 1] + 1     # known equal length (the breakpoint symbol is 0 in both)
        b = oi[t]
        if oj[t] < b:
            b = oj[t]
        x = ci[t]
        y = cj[t]
        while a < b:
            L = (a + b + 1) >> 1
            if (H[i + L] - x) * m % P == (H[j + L] - y) % P:
                a = L
            else:
                b = L - 1
        return a
    def sym(i, L):
        v = d[i + L]
        return v if v <= L else 0
    def cmp(i, j):
        if i == j:
            return 0
        L = lcp_of(i, j)
        if j + L >= n and j > i:
            return 1
        if i + L >= n and i > j:
            return -1
        return -1 if sym(i, L) < sym(j, L) else 1
    W = 14
    buckets = {}
    for i in range(n):
        key = 0
        for L in range(W):
            if i + L < n:
                v = d[i + L]
                key = key * 16 + (v + 1 if v <= L else 1)
            else:
                key *= 16
        if key in buckets:
            buckets[key].append(i)
        else:
            buckets[key] = [i]
    res = []
    ck = cmp_to_key(cmp)
    for key in sorted(buckets):
        b = buckets[key]
        if len(b) > 1:
            b.sort(key=ck)
        res += b
    lcp = [0] * n
    for i in range(1, n):
        lcp[i] = lcp_of(res[i - 1], res[i])
    return res, lcp
def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    q = int(data[1])
    s = [ord(c) - 97 for c in data[2]]
    n = len(s)
    sa, lcp = enc_order(s, 26)
    rnk = [0] * n
    for i, v in enumerate(sa):
        rnk[v] = i
    # sp[k][i] = min lcp[i:i+2^k]
    sp = [lcp]
    j = 1
    while 2 * j <= n:
        a = sp[-1]
        sp.append([min(a[i], a[i + j]) for i in range(n - 2 * j + 1)])
        j *= 2
    out = []
    for t in range(q):
        l = int(data[3 + 2 * t]) - 1
        r = int(data[4 + 2 * t])
        m = r - l
        lo = hi = rnk[l]
        for k in range(len(sp) - 1, -1, -1):
            a = sp[k]
            w = 1 << k
            # move right: lcp[hi+1 .. hi+w] >= m
            if hi + w < n and a[hi + 1] >= m:
                hi += w
            # move left: lcp[lo-w+1 .. lo] >= m
            if lo - w >= 0 and a[lo - w + 1] >= m:
                lo -= w
        out.append(hi - lo + 1)
    emit('\n'.join(map(str, out)))
main()
