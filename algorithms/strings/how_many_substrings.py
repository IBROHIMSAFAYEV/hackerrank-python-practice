# HackerRank: How Many Substrings?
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
    data = sys.stdin.read().split()
    q = int(data[1])
    s = [ord(c) - 97 for c in data[2]]
    n = len(s)
    size, nxt, ln, link, cnt, order, ends = build_sam(s)
    nxt = None
    sz = [1] * size
    heavy = [-1] * size
    for i in range(size - 1, 0, -1):
        v = order[i]
        p = link[v]
        sz[p] += sz[v]
        if heavy[p] == -1 or sz[v] > sz[heavy[p]]:
            heavy[p] = v
    top = [0] * size
    for i in range(1, size):
        v = order[i]
        p = link[v]
        top[v] = top[p] if heavy[p] == v else v
    stk_e = [None] * size
    stk_p = [None] * size
    for v in range(size):
        if top[v] == v:
            stk_e[v] = []
            stk_p[v] = []
    qs = [[] for _ in range(n)]
    for i in range(q):
        qs[int(data[4 + 2 * i])].append((int(data[3 + 2 * i]), i))
    ans = [0] * q
    # removed starts: range add, prefix sum (two fenwick trees)
    b1 = [0] * (n + 2)
    b2 = [0] * (n + 2)
    removed = 0
    for r in range(n):
        v = ends[r]
        while v > 0:
            t = top[v]
            E = stk_e[t]
            Q = stk_p[t]
            lv = ln[v]
            prev = ln[link[t]] if t else 0
            while E and prev < lv:
                e = E[-1]
                p = Q[-1]
                if e <= lv:
                    E.pop()
                    Q.pop()
                    x = e
                else:
                    x = lv
                if x > prev:
                    # lengths prev+1..x ended at p: starts p-x+1 .. p-prev
                    a = p - x + 2          # 1-based
                    b = p - prev + 2       # one past the end, 1-based
                    k = a
                    w = a - 1
                    while k <= n:
                        b1[k] += 1
                        b2[k] += w
                        k += k & -k
                    k = b
                    w = b - 1
                    while k <= n:
                        b1[k] -= 1
                        b2[k] -= w
                        k += k & -k
                    removed += x - prev
                    prev = x
            E.append(lv)
            Q.append(r)
            v = link[t]
        for l, i in qs[r]:
            m = r - l + 1
            # removed with start < l  (1-based prefix l)
            k = l
            x = 0
            y = 0
            while k:
                x += b1[k]
                y += b2[k]
                k &= k - 1
            ans[i] = m * (m + 1) // 2 - (removed - (x * l - y))
    emit('\n'.join(map(str, ans)))
main()
