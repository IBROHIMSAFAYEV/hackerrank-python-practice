# HackerRank: Divisibility

import sys
from itertools import accumulate


def main():
    data = sys.stdin.buffer.read().split()
    P, Q = int(data[0]), int(data[1])
    s = data[2].decode()
    n = len(s)
    B = [int(x) - 1 for x in data[3:3 + 2 * Q:2]]
    E = [int(x) for x in data[4:4 + 2 * Q:2]]
    # P = g * p, p coprime to 10, g divides 10^k
    p = P
    v2 = v5 = 0
    while p % 2 == 0:
        p //= 2
        v2 += 1
    while p % 5 == 0:
        p //= 5
        v5 += 1
    k = max(v2, v5)
    g = P // p
    # substring [i, j) with j - i >= k is divisible by P iff
    # suf[i] == suf[j] (mod p) and its last k digits are divisible by g
    suf = [0] * (n + 1)
    t = 1 % p
    x = 0
    for i in range(n - 1, -1, -1):
        x = (x + int(s[i]) * t) % p
        t = t * 10 % p
        suf[i] = x
    good = [1] * (n + 1)
    ans = [0] * Q
    if k:
        good = [0 if int(s[max(0, j - k):j] or 0) % g else 1 for j in range(n + 1)]
        digits = list(map(int, s))
        val = [0] * n
        for L in range(1, min(k, n + 1)):
            val = [(v * 10 + d) % P for v, d in zip(val, digits[L - 1:])]
            # correction for substrings shorter than k digits
            pre = [0]
            pre += accumulate([(not v) - (w and a == b) for v, w, a, b in
                               zip(val, good[L:], suf, suf[L:])])
            if any(pre):
                ans = [a + pre[e - L + 1] - pre[b] if e - b >= L else a
                       for a, b, e in zip(ans, B, E)]
    if p == 1:
        c = [0] + list(accumulate(good))
        w = [0] + list(accumulate([j * y for j, y in enumerate(good)]))
        ans = [a + w[e + 1] - w[b + 1] - b * (c[e + 1] - c[b + 1])
               for a, b, e in zip(ans, B, E)]
        print('\n'.join(map(str, ans)))
        return

    size = {}
    for x in suf:
        size[x] = size.get(x, 0) + 1
    ids = {}
    cls = []
    wt = []
    where = [0]
    BIG = 1 << 20
    MASK = BIG - 1
    for x, y in zip(suf, good):
        if size[x] > 1:
            cls.append(ids.setdefault(x, len(ids)))
            wt.append(1 + BIG if y else 1)
        where.append(len(cls))
    m = len(cls)
    block = max(1, int(1.7 * m / (Q ** 0.5 + 1)) + 1)
    todo = []
    for i in range(Q):
        l, r = where[B[i]], where[E[i] + 1]
        if r - l > 1:
            b = l // block
            todo.append((b, -r if b & 1 else r, l, i))
    todo.sort()
    cnt = [0] * (len(ids) + 1)
    l = r = cur = 0
    if k == 0:
        for b, R, L, i in todo:
            if R < 0:
                R = -R
            if L < l:
                for x in cls[L:l]:
                    c = cnt[x]
                    cur += c
                    cnt[x] = c + 1
                l = L
            if R > r:
                for x in cls[r:R]:
                    c = cnt[x]
                    cur += c
                    cnt[x] = c + 1
            if L > l:
                for x in cls[l:L]:
                    c = cnt[x] - 1
                    cur -= c
                    cnt[x] = c
                l = L
            if R < r:
                for x in cls[R:r]:
                    c = cnt[x] - 1
                    cur -= c
                    cnt[x] = c
            r = R
            ans[i] += cur
    else:
        for b, R, L, i in todo:
            if R < 0:
                R = -R
            if L < l:
                for j in range(l - 1, L - 1, -1):
                    x = cls[j]
                    c = cnt[x]
                    cur += c >> 20
                    cnt[x] = c + wt[j]
                l = L
            if R > r:
                for x, y in zip(cls[r:R], wt[r:R]):
                    c = cnt[x]
                    if y > 1:
                        cur += c & MASK
                    cnt[x] = c + y
            if L > l:
                for x, y in zip(cls[l:L], wt[l:L]):
                    c = cnt[x] - y
                    cur -= c >> 20
                    cnt[x] = c
                l = L
            if R < r:
                for j in range(r - 1, R - 1, -1):
                    x = cls[j]
                    y = wt[j]
                    c = cnt[x] - y
                    if y > 1:
                        cur -= c & MASK
                    cnt[x] = c
            r = R
            ans[i] += cur
    print('\n'.join(map(str, ans)))


main()
