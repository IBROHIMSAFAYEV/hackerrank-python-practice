# HackerRank: Functional Palindromes

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_left
from itertools import accumulate
def main():
    d = sys.stdin.buffer.read().split()
    n = int(d[0]); q = int(d[1])
    s = d[2]
    n = len(s)
    # palindromic tree: distinct palindromes with a start position and a multiplicity
    ln = [-1, 0]; link = [0, 0]; to = [{}, {}]; cnt = [0, 0]; beg = [0, 0]
    last = 1
    for i in range(n):
        c = s[i]
        v = last
        while i - ln[v] - 1 < 0 or s[i - ln[v] - 1] != c:
            v = link[v]
        if c in to[v]:
            last = to[v][c]
        else:
            L = ln[v] + 2
            if L == 1:
                lk = 1
            else:
                w = link[v]
                while s[i - ln[w] - 1] != c:
                    w = link[w]
                lk = to[w][c]
            last = to[v][c] = len(ln)
            ln.append(L); link.append(lk); to.append({}); cnt.append(0); beg.append(i - L + 1)
        cnt[last] += 1
    for v in range(len(ln) - 1, 1, -1):
        cnt[link[v]] += cnt[v]
    # suffix array by doubling
    rk = list(s)
    k = 1
    B = n + 300
    while True:
        key = [a * B + b + 1 for a, b in zip(rk, rk[k:])] + [a * B for a in rk[n-k:]] if k < n else [a * B for a in rk]
        sa = sorted(range(n), key=key.__getitem__)
        r = 0; pk = key[sa[0]]
        for i in sa:
            t = key[i]
            if t != pk:
                r += 1; pk = t
            rk[i] = r
        if r == n - 1:
            break
        k *= 2
    lcp = [0] * n
    h = 0
    for i in range(n):
        r = rk[i]
        if r:
            j = sa[r-1]
            m = n - max(i, j)
            while h < m and s[i+h] == s[j+h]:
                h += 1
            lcp[r] = h
            if h:
                h -= 1
        else:
            h = 0
    # sort palindromes by (first suffix having it as a prefix, length)
    at = [[] for _ in range(n)]
    for v in range(2, len(ln)):
        at[rk[beg[v]]].append(v)
    vals = []; pos = []
    items = []
    for i in range(n):
        x = lcp[i] if i else -1
        while vals and vals[-1] >= x:
            vals.pop(); pos.pop()
        vals.append(x); pos.append(i)
        for v in at[i]:
            items.append((pos[bisect_left(vals, ln[v]) - 1], ln[v], v))
    items.sort()
    M = 10**9 + 7
    H = [0] * (n + 1); P = [1] * (n + 1)
    for i in range(n):
        H[i+1] = (H[i] * 100001 + s[i]) % M
        P[i+1] = P[i] * 100001 % M
    val = []
    for _, L, v in items:
        b = beg[v]
        val.append((H[b+L] - H[b] * P[L]) % M)
    acc = list(accumulate(cnt[v] for _, _, v in items))
    out = []
    for x in d[3:3+q]:
        i = bisect_left(acc, int(x))
        out.append(val[i] if i < len(val) else -1)
    OUT(chr(10).join(map(str, out)))
main()
