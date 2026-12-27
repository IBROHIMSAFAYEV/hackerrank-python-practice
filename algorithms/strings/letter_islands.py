# HackerRank: Letter Islands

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
    s = [ord(c) - 97 for c in data[0]]
    K = int(data[1])
    n = len(s)
    size, nxt, ln, link, cnt, order, ends = build_sam(s)
    nxt = None
    pos = [-1] * size
    for i, v in enumerate(ends):
        pos[v] = i
    sz = [0] * size
    heavy = [-1] * size
    for i in range(size - 1, 0, -1):
        v = order[i]
        sz[v] += 1
        p = link[v]
        sz[p] += sz[v]
        if heavy[p] == -1 or sz[v] > sz[heavy[p]]:
            heavy[p] = v
    sz[0] += 1
    # euler order, heavy child first
    child = [-1] * size
    sib = [-1] * size
    for v in range(1, size):
        p = link[v]
        sib[v] = child[p]
        child[p] = v
    tin = [0] * size
    seq = []
    st = [0]
    while st:
        v = st.pop()
        tin[v] = len(seq)
        seq.append(v)
        c = child[v]
        h = heavy[v]
        while c != -1:
            if c != h:
                st.append(c)
            c = sib[c]
        if h != -1:
            st.append(h)
    # set of positions: 3-level bitset (32-bit words)
    n1 = (n >> 5) + 1
    n2 = (n1 >> 5) + 1
    n3 = (n2 >> 5) + 1
    b0 = [0] * n1
    b1 = [0] * n2
    b2 = [0] * n3
    b3 = [0] * ((n3 >> 5) + 1)
    levels = [b0, b1, b2, b3]
    def succ(x):
        # smallest element > x or -1
        for h in range(4):
            lev = levels[h]
            w = x >> 5
            if w >= len(lev):
                return -1
            m = lev[w] >> (x & 31) >> 1
            if m:
                x += 1 + LOW[(m & -m) % 37]
                for g in range(h - 1, -1, -1):
                    m = levels[g][x]
                    x = (x << 5) | LOW[(m & -m) % 37]
                return x
            x = w
        return -1
    def pred(x):
        for h in range(4):
            lev = levels[h]
            w = x >> 5
            m = lev[w] & ((1 << (x & 31)) - 1)
            if m:
                x = (w << 5) | (m.bit_length() - 1)
                for g in range(h - 1, -1, -1):
                    x = (x << 5) | (levels[g][x].bit_length() - 1)
                return x
            x = w
        return -1
    LOW = [0] * 37
    for i in range(32):
        LOW[(1 << i) % 37] = i
    LOG = 1
    while LOG * 2 <= n:
        LOG *= 2
    bit = [0] * (n + 1)     # multiset of gaps
    def upd(i, d):
        while i <= n:
            bit[i] += d
            i += i & -i
    ans = 0
    count = 0               # positions currently in the set
    # process heavy paths bottom-up: each path handled independently
    for top in range(size):
        if top and heavy[link[top]] == top:
            continue
        path = []
        v = top
        while v != -1:
            path.append(v)
            v = heavy[v]
        added = []
        for v in reversed(path):
            h = heavy[v]
            a = tin[v]
            b = tin[v] + sz[v]
            todo = [pos[v]] if pos[v] >= 0 else []
            if h != -1:
                for i in range(a + 1 + sz[h], b):
                    if pos[seq[i]] >= 0:
                        todo.append(pos[seq[i]])
            for x in todo:
                p = pred(x)
                q = succ(x)
                if p >= 0 and q >= 0:
                    upd(q - p, -1)
                if p >= 0:
                    upd(x - p, 1)
                if q >= 0:
                    upd(q - x, 1)
                b0[x >> 5] |= 1 << (x & 31)
                y = x >> 5
                b1[y >> 5] |= 1 << (y & 31)
                y >>= 5
                b2[y >> 5] |= 1 << (y & 31)
                y >>= 5
                b3[y >> 5] |= 1 << (y & 31)
                added.append(x)
                count += 1
            if v == 0:
                continue
            g = count - 1        # number of gaps
            if g < K - 1:
                continue
            # D_j = j-th largest gap; need D_K <= L < D_{K-1}
            lo = ln[link[v]] + 1
            hi = ln[v]
            if K - 1 >= 1:
                r = g - (K - 1) + 1      # rank from smallest
                x = 0
                step = LOG
                while step:
                    if x + step <= n and bit[x + step] < r:
                        x += step
                        r -= bit[x]
                    step >>= 1
                if x < hi:               # D = x + 1, L <= x
                    hi = x
            if g >= K:
                r = g - K + 1
                x = 0
                step = LOG
                while step:
                    if x + step <= n and bit[x + step] < r:
                        x += step
                        r -= bit[x]
                    step >>= 1
                if x + 1 > lo:
                    lo = x + 1
            if lo <= hi:
                ans += hi - lo + 1
        # clear
        if len(added) > 1:
            added.sort()
            for i in range(1, len(added)):
                upd(added[i] - added[i - 1], -1)
        for x in added:
            b0[x >> 5] = 0
            b1[x >> 10] = 0
            b2[x >> 15] = 0
            b3[x >> 20] = 0
        count = 0
    emit(str(ans))
main()
