# HackerRank: String Function Calculation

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
def main():
    t = [ord(c) - 97 for c in sys.stdin.readline().strip()]
    size, nxt, ln, link, cnt, order, ends = build_sam(t)
    best = 0
    for i in range(size - 1, 0, -1):
        v = order[i]
        best = max(best, ln[v] * cnt[v])
        cnt[link[v]] += cnt[v]
    emit(str(best))
main()
