# HackerRank: Build a Palindrome

import os, sys
from array import array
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
def build_sam(s):
    # s: list of ints 0..25
    m = 2 * len(s) + 2
    nxt = array('i', [-1]) * (26 * m)
    ln = [0] * m
    link = [-1] * m
    cnt = [0] * m
    ends = [0] * len(s)
    size = 1
    last = 0
    for idx, c in enumerate(s):
        cur = size
        size += 1
        ln[cur] = ln[last] + 1
        cnt[cur] = 1
        ends[idx] = cur
        p = last
        while p != -1 and nxt[p * 26 + c] == -1:
            nxt[p * 26 + c] = cur
            p = link[p]
        if p == -1:
            link[cur] = 0
        else:
            q = nxt[p * 26 + c]
            if ln[q] == ln[p] + 1:
                link[cur] = q
            else:
                cl = size
                size += 1
                ln[cl] = ln[p] + 1
                nxt[cl * 26:cl * 26 + 26] = nxt[q * 26:q * 26 + 26]
                link[cl] = link[q]
                link[q] = cl
                link[cur] = cl
                while p != -1 and nxt[p * 26 + c] == q:
                    nxt[p * 26 + c] = cl
                    p = link[p]
        last = cur
    # states ordered by length
    b = [0] * (len(s) + 2)
    for v in range(size):
        b[ln[v] + 1] += 1
    for i in range(len(s) + 1):
        b[i + 1] += b[i]
    order = [0] * size
    for v in range(size):
        order[b[ln[v]]] = v
        b[ln[v]] += 1
    return size, nxt, ln, link, cnt, order, ends
def longest_pal_from(s):
    n = len(s)
    res = [0] * (n + 1)
    # odd centres
    best = [-1] * (n + 1)
    d = [0] * n
    l = 0
    r = -1
    for i in range(n):
        k = 1 if i > r else min(d[l + r - i], r - i + 1)
        while i - k >= 0 and i + k < n and s[i - k] == s[i + k]:
            k += 1
        d[i] = k
        if i + k - 1 > r:
            l = i - k + 1
            r = i + k - 1
        if best[i - k + 1] < i:
            best[i - k + 1] = i
    c = -1
    for i in range(n):
        if best[i] > c:
            c = best[i]
        if c >= i:
            res[i] = 2 * (c - i) + 1
    # even centres: centre between i-1 and i
    best = [-1] * (n + 1)
    d = [0] * n
    l = 0
    r = -1
    for i in range(n):
        k = 0 if i > r else min(d[l + r - i + 1], r - i + 1)
        while i - k - 1 >= 0 and i + k < n and s[i - k - 1] == s[i + k]:
            k += 1
        d[i] = k
        if i + k - 1 > r:
            l = i - k
            r = i + k - 1
        if k and best[i - k] < i:
            best[i - k] = i
    c = -1
    for i in range(n):
        if best[i] > c:
            c = best[i]
        if c > i and 2 * (c - i) > res[i]:
            res[i] = 2 * (c - i)
    return res
def match_ends(x, y):
    # for each prefix end i of x: longest suffix of x[:i] occurring in y
    size, nxt, ln, link, cnt, order, ends = build_sam(y)
    res = [0] * (len(x) + 1)
    v = 0
    l = 0
    for i, c in enumerate(x):
        while v and nxt[v * 26 + c] == -1:
            v = link[v]
            l = ln[v]
        w = nxt[v * 26 + c]
        if w != -1:
            v = w
            l += 1
        else:
            l = 0
        res[i + 1] = l
    return res
def solve(a, b):
    x = [ord(c) - 97 for c in a]
    y = [ord(c) - 97 for c in b][::-1]
    n = len(x)
    joined = x + [26] + y
    best = 0
    cands = []
    for s, t, off in ((x, y, 0), (y, x, n + 1)):
        pal = longest_pal_from(s)
        m = match_ends(s, t)
        for i in range(len(s) + 1):
            if m[i]:
                tot = 2 * m[i] + pal[i]
                if tot > best:
                    best = tot
                    cands = []
                if tot == best:
                    cands.append((off + i - m[i]))
    if not best:
        return '-1'
    if len(cands) > 1:
        sa = sa_is(joined, 26)
        rnk = [0] * len(joined)
        for i, v in enumerate(sa):
            rnk[v] = i
        p = min(cands, key=lambda z: rnk[z])
    else:
        p = cands[0]
    h = joined[p:p + (best + 1) // 2]
    full = h + h[:best // 2][::-1]
    return ''.join(chr(97 + c) for c in full)
def main():
    data = sys.stdin.read().split()
    emit('\n'.join(solve(data[1 + 2 * i], data[2 + 2 * i]) for i in range(int(data[0]))))
main()
