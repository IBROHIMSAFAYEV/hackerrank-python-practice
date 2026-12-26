# HackerRank: Pseudo-Isomorphic Substrings
import os, sys, random
from functools import cmp_to_key
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def sa_is(s, upper):
    n = len(s)
    if n == 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1] if s[0] < s[1] else [1, 0]
    sa = [0] * n
    ls = [False] * n
    for i in range(n - 2, -1, -1):
        ls[i] = ls[i + 1] if s[i] == s[i + 1] else s[i] < s[i + 1]
    sum_l = [0] * (upper + 2)
    sum_s = [0] * (upper + 2)
    for i in range(n):
        if not ls[i]:
            sum_s[s[i]] += 1
        else:
            sum_l[s[i] + 1] += 1
    for i in range(upper + 1):
        sum_s[i] += sum_l[i]
        if i < upper:
            sum_l[i + 1] += sum_s[i]

    def induce(lms):
        for i in range(n):
            sa[i] = -1
        buf = sum_s[:]
        for d in lms:
            if d == n:
                continue
            sa[buf[s[d]]] = d
            buf[s[d]] += 1
        buf = sum_l[:]
        sa[buf[s[n - 1]]] = n - 1
        buf[s[n - 1]] += 1
        for i in range(n):
            v = sa[i]
            if v >= 1 and not ls[v - 1]:
                c = s[v - 1]
                sa[buf[c]] = v - 1
                buf[c] += 1
        buf = sum_l[:]
        for i in range(n - 1, -1, -1):
            v = sa[i]
            if v >= 1 and ls[v - 1]:
                c = s[v - 1] + 1
                buf[c] -= 1
                sa[buf[c]] = v - 1

    lms_map = [-1] * (n + 1)
    lms = []
    for i in range(1, n):
        if not ls[i - 1] and ls[i]:
            lms_map[i] = len(lms)
            lms.append(i)
    m = len(lms)
    induce(lms)
    if m:
        sorted_lms = [v for v in sa if lms_map[v] != -1]
        rec_s = [0] * m
        rec_upper = 0
        rec_s[lms_map[sorted_lms[0]]] = 0
        for i in range(1, m):
            l = sorted_lms[i - 1]
            r = sorted_lms[i]
            end_l = lms[lms_map[l] + 1] if lms_map[l] + 1 < m else n
            end_r = lms[lms_map[r] + 1] if lms_map[r] + 1 < m else n
            same = True
            if end_l - l != end_r - r:
                same = False
            else:
                while l < end_l:
                    if s[l] != s[r]:
                        break
                    l += 1
                    r += 1
                if l == n or s[l] != s[r]:
                    same = False
            if not same:
                rec_upper += 1
            rec_s[lms_map[sorted_lms[i]]] = rec_upper
        rec_sa = sa_is(rec_s, rec_upper)
        induce([lms[x] for x in rec_sa])
    return sa


def lcp_array(s, sa):
    n = len(s)
    rnk = [0] * n
    for i in range(n):
        rnk[sa[i]] = i
    lcp = [0] * n  # lcp[i] = lcp(sa[i-1], sa[i])
    h = 0
    for i in range(n):
        if h > 0:
            h -= 1
        r = rnk[i]
        if r == 0:
            h = 0
            continue
        j = sa[r - 1]
        while i + h < n and j + h < n and s[i + h] == s[j + h]:
            h += 1
        lcp[r] = h
    return lcp, rnk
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
    # Primary key: first W encoded symbols as bytes. A distance > W always lies at a
    # first occurrence inside the window, so it is zeroed and one byte is enough.
    W = 250
    raw = bytes([v if v < 255 else 255 for v in d])
    keys = []
    for i in range(n):
        k = bytearray(raw[i:i + W])
        for o in off[i]:
            if o >= len(k):
                break
            k[o] = 0
        keys.append(bytes(k))
    idx = sorted(range(n), key=keys.__getitem__)
    ck = cmp_to_key(cmp)
    rd = None
    res = []
    p = 0
    while p < n:
        q = p + 1
        k = keys[idx[p]]
        while q < n and keys[idx[q]] == k:
            q += 1
        g = idx[p:q]
        if q - p > 1:
            if q - p > 8 and all(len(off[i]) < 2 or off[i][-2] < W for i in g):
                # beyond the window the encoding equals the plain distance string
                if rd is None:
                    comp = {v: j for j, v in enumerate(sorted(set(d)))}
                    sd = sa_is([comp[v] for v in d], len(comp))
                    rd = [-1] * (n + W + 1)
                    for j, v in enumerate(sd):
                        rd[v] = j
                g.sort(key=lambda i: rd[i + W])
            else:
                g.sort(key=ck)
        res += g
        p = q
    lcp = [0] * n
    for i in range(1, n):
        lcp[i] = lcp_of(res[i - 1], res[i])
    return res, lcp
def main():
    s = [ord(c) - 97 for c in sys.stdin.readline().strip()][::-1]
    n = len(s)
    sa, lcp = enc_order(s, 26)
    rnk = [0] * n
    for i, v in enumerate(sa):
        rnk[v] = i
    # delete suffixes 0,1,2,... ; new[i] = (n-i) - best lcp with later suffixes
    L = lcp + [0]            # L[r] = lcp between r and its predecessor
    prv = list(range(-1, n - 1))
    nxt = list(range(1, n + 1))
    new = [0] * n
    for i in range(n):
        r = rnk[i]
        p = prv[r]
        q = nxt[r]
        a = L[r]
        b = L[q]
        new[i] = n - i - (a if a > b else b)
        if a < b:
            L[q] = a
        if p >= 0:
            nxt[p] = q
        if q < n:
            prv[q] = p
    out = []
    c = 0
    for i in range(n - 1, -1, -1):
        c += new[i]
        out.append(c)
    emit('\n'.join(map(str, out)))
main()
