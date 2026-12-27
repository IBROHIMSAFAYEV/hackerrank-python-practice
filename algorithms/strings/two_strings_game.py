# HackerRank: Two Strings Game

import os, sys
from array import array
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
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
def prep(t):
    size, nxt, ln, link, cnt, order, ends = build_sam([ord(c) - 97 for c in t])
    g = [0] * size
    num = [0] * 28      # distinct substrings by grundy value
    for i in range(size - 1, -1, -1):
        v = order[i]
        m = 0
        for k in range(v * 26, v * 26 + 26):
            w = nxt[k]
            if w != -1:
                m |= 1 << g[w]
        x = 0
        while m >> x & 1:
            x += 1
        g[v] = x
        num[x] += ln[v] - ln[link[v]] if v else 1
    return size, nxt, order, g, num
def kth(size, nxt, order, g, weight, k):
    # weight[grundy] = pairs won by stopping there; returns word, state, remaining k
    W = [0] * size
    for i in range(size - 1, -1, -1):
        v = order[i]
        t = weight[g[v]]
        for e in range(v * 26, v * 26 + 26):
            w = nxt[e]
            if w != -1:
                t += W[w]
        W[v] = t
    if W[0] < k:
        return None
    v = 0
    res = []
    while True:
        t = weight[g[v]]
        if k <= t:
            return ''.join(res), v, k
        k -= t
        for c in range(26):
            w = nxt[v * 26 + c]
            if w != -1:
                if k <= W[w]:
                    res.append(chr(97 + c))
                    v = w
                    break
                k -= W[w]
def main():
    data = sys.stdin.read().split()
    k = int(data[2])
    b = prep(data[4])
    tot = sum(b[4])
    a = prep(data[3])
    r = kth(a[0], a[1], a[2], a[3], [tot - x for x in b[4]], k)
    if r is None:
        emit('no solution')
        return
    word, v, k = r
    ga = a[3][v]
    a = None
    r = kth(b[0], b[1], b[2], b[3], [0 if x == ga else 1 for x in range(28)], k)
    emit(word + '\n' + r[0])
main()
