# HackerRank: BST maintenance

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
    n = data[0]
    a = data[1:n + 1]
    t = [0] * (n + 2)
    for i, v in enumerate(a):
        t[v] = i + 1
    L = list(range(-1, n + 1))
    R = list(range(1, n + 3))
    par = [0] * (n + 2)
    for v in reversed(a):
        l = L[v]
        r = R[v]
        par[v] = l if t[l] > t[r] else r
        R[l] = r
        L[r] = l
    root = a[0]
    par[root] = 0
    dep = [0] * (n + 2)
    for v in a:
        if v != root:
            dep[v] = dep[par[v]] + 1
    out = []
    tot = 0
    sd = 0
    if sum(dep) <= 25 * 10 ** 6:
        cnt = [0] * (n + 2)
        for i, v in enumerate(a):
            s = 0
            x = v
            while x != root:
                c = cnt[x]
                s += c
                cnt[x] = c + 1
                x = par[x]
            tot += i * dep[v] + sd - 2 * s
            sd += dep[v]
            out.append(tot)
    else:
        size = [1] * (n + 2)
        heavy = [0] * (n + 2)
        size[0] = 0
        for v in reversed(a):
            q = par[v]
            size[q] += size[v]
            if not heavy[q] or size[v] > size[heavy[q]]:
                heavy[q] = v
        top = [0] * (n + 2)
        pos = [0] * (n + 2)
        base = [0] * (n + 2)
        clen = [0] * (n + 2)
        c = 0
        for v in a:
            if v == root or heavy[par[v]] != v:
                x = v
                k = 0
                while x:
                    k += 1
                    top[x] = v
                    pos[x] = k
                    x = heavy[x]
                base[v] = c
                clen[v] = k
                c += k
        # every update/query is a prefix of a chain:
        # sum over earlier u of min(pos_u, pos_v)
        bc = [0] * (n + 2)
        bs = [0] * (n + 2)
        through = [0] * (n + 2)
        for i, v in enumerate(a):
            s = 0
            x = v
            while x:
                h = top[x]
                z = pos[x]
                m = clen[h]
                o = base[h]
                k = z
                cc = ss = 0
                while k:
                    cc += bc[o + k]
                    ss += bs[o + k]
                    k &= k - 1
                s += ss + (through[h] - cc) * z
                through[h] += 1
                k = z
                while k <= m:
                    bc[o + k] += 1
                    bs[o + k] += z
                    k += k & -k
                x = par[h]
            s -= i               # the root itself is not counted
            tot += i * dep[v] + sd - 2 * s
            sd += dep[v]
            out.append(tot)
    emit('\n'.join(map(str, out)))
main()
