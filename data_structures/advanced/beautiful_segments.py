# HackerRank: Beautiful Segments

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]
    a = data[2:n + 2]
    # groups ending at r: [value, smallest l]
    ends = []
    cur = []
    for r in range(n):
        x = a[r]
        nx = []
        for v, l in cur:
            v &= x
            if not nx or nx[-1][0] != v:
                nx.append((v, l))
        if not nx or nx[-1][0] != x:
            nx.append((x, r))
        cur = nx
        ends.append(nx)
    ev = []
    cur = []
    for l in range(n - 1, -1, -1):
        x = a[l]
        nx = []                 # (value, largest r), values increasing towards l
        for v, r in cur:
            v &= x
            if not nx or nx[-1][0] != v:
                nx.append((v, r))
        if not nx or nx[-1][0] != x:
            nx.append((x, l))
        cur = nx
        for i in range(len(nx)):
            v, r = nx[i]
            if v:
                nr = nx[i + 1][1] if i + 1 < len(nx) else l - 1
                ev.append((v, l + 1, r - nr))
    ev.sort(reverse=True)
    qs = []
    p = n + 2
    ans = [0] * q
    for i in range(q):
        qs.append((data[p + 2], data[p] - 1, data[p + 1] - 1, i))
        p += 3
    qs.sort(reverse=True)
    bit = [0] * (n + 1)
    e = 0
    m = len(ev)
    for X, L, R, i in qs:
        while e < m and ev[e][0] > X:
            v, k, c = ev[e]
            e += 1
            while k <= n:
                bit[k] += c
                k += k & -k
        s = R + 1               # smallest l with AND[l..R] > X
        for v, l in ends[R]:
            if v > X:
                s = l
                break
        if s < L:
            s = L
        bad = (R - s + 1) * (R - s + 2) // 2
        k = s
        while k:
            bad += bit[k]
            k &= k - 1
        k = L
        while k:
            bad -= bit[k]
            k &= k - 1
        z = R - L + 1
        ans[i] = z * (z + 1) // 2 - bad
    emit('\n'.join(map(str, ans)))
main()
