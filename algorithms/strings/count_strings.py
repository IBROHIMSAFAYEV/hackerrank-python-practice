# HackerRank: Count Strings

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
MOD = 10 ** 9 + 7
def parse(r):
    # Thompson NFA; returns eps, trans, start, end
    eps = []
    tr = []
    def new():
        eps.append([])
        tr.append(None)
        return len(eps) - 1
    pos = 0
    def expr():
        nonlocal pos
        c = r[pos]
        if c != '(':
            pos += 1
            a = new()
            b = new()
            tr[a] = (c, b)
            return a, b
        pos += 1
        a, b = expr()
        if r[pos] == '*':
            pos += 2
            s = new()
            e = new()
            eps[s] += [a, e]
            eps[b] += [a, e]
            return s, e
        if r[pos] == '|':
            pos += 1
            c1, d = expr()
            pos += 1
            s = new()
            e = new()
            eps[s] += [a, c1]
            eps[b].append(e)
            eps[d].append(e)
            return s, e
        c1, d = expr()
        pos += 1
        eps[b].append(c1)
        return a, d
    s, e = expr()
    return eps, tr, s, e
def bm(seq):
    C = [1]
    B = [1]
    L = 0
    m = 1
    b = 1
    for n in range(len(seq)):
        d = seq[n]
        for i in range(1, L + 1):
            if i < len(C):
                d = (d + C[i] * seq[n - i]) % MOD
        if d == 0:
            m += 1
            continue
        coef = d * pow(b, MOD - 2, MOD) % MOD
        T = C[:]
        if len(C) < len(B) + m:
            C += [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % MOD
        if 2 * L <= n:
            L = n + 1 - L
            B = T
            b = d
            m = 1
        else:
            m += 1
    C = C[:L + 1] + [0] * (L + 1 - len(C))
    return [(-x) % MOD for x in C[1:]]
def kth(seq, rec, n):
    L = len(rec)
    if n < len(seq):
        return seq[n]
    if L == 0:
        return 0
    def mul(a, b):
        res = [0] * (2 * L)
        for i in range(L):
            x = a[i]
            if x:
                for j in range(L):
                    res[i + j] = (res[i + j] + x * b[j]) % MOD
        for i in range(2 * L - 1, L - 1, -1):
            x = res[i]
            if x:
                for j in range(L):
                    res[i - 1 - j] = (res[i - 1 - j] + x * rec[j]) % MOD
        return res[:L]
    cur = [1] + [0] * (L - 1)
    for bit in bin(n)[2:]:
        cur = mul(cur, cur)
        if bit == '1':
            top = cur[-1]
            cur = [0] + cur[:-1]
            if top:
                for j in range(L):
                    cur[L - 1 - j] = (cur[L - 1 - j] + top * rec[j]) % MOD
    return sum(cur[i] * seq[i] for i in range(L)) % MOD
def solve(r, l):
    eps, tr, s, e = parse(r)
    def closure(x):
        seen = set(x)
        st = list(x)
        while st:
            v = st.pop()
            for w in eps[v]:
                if w not in seen:
                    seen.add(w)
                    st.append(w)
        return frozenset(v for v in seen if tr[v] is not None or v == e)
    st0 = closure([s])
    ids = {st0: 0}
    order = [st0]
    edges = []
    for cur in order:
        row = []
        for c in 'ab':
            t = [tr[v][1] for v in cur if tr[v] is not None and tr[v][0] == c]
            if not t:
                continue
            nx = closure(t)
            if nx not in ids:
                ids[nx] = len(order)
                order.append(nx)
            row.append(ids[nx])
        edges.append(row)
    m = len(order)
    f = [1 if e in x else 0 for x in order]
    seq = []
    for _ in range(min(l, 2 * m + 4) + 1):
        seq.append(f[0])
        f = [sum(f[w] for w in row) % MOD for row in edges]
    if l < len(seq):
        return seq[l]
    return kth(seq, bm(seq), l)
def main():
    data = sys.stdin.read().split()
    out = []
    for i in range(int(data[0])):
        out.append(solve(data[1 + 2 * i], int(data[2 + 2 * i])))
    emit('\n'.join(map(str, out)))
main()
