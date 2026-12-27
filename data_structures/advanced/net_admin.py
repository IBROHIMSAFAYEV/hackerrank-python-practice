# HackerRank: Network administration

import sys
from array import array
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n, L, A, T = D[:4]
    n += 1
    B = 300
    U = D[4:4+3*L:3]; V = D[5:4+3*L:3]; own = D[6:4+3*L:3]
    E = {}
    I1 = array('i', [-1])*(n*(A+1)); I2 = array('i', [-1])*(n*(A+1))
    for e in range(L):
        u = U[e]; v = V[e]
        E[u*n+v] = e
        b = own[e]*n
        for k in (b+u, b+v):
            if I1[k] < 0:
                I1[k] = e
            else:
                I2[k] = e
    val = [0]*L
    vg = val.__getitem__
    ch = [-1]*L
    X = []; S = []; po = []
    P = []
    def newchunk(es, p):
        c = len(X)
        X.append(es); S.append(sum(map(vg, es))); po.append(p)
        for e in es:
            ch[e] = c
        return c
    for e in range(L):
        if ch[e] >= 0:
            continue
        b = own[e]*n
        if I2[b+U[e]] < 0:
            x = V[e]
        elif I2[b+V[e]] < 0:
            x = U[e]
        else:
            continue
        s = []
        f = e
        while True:
            s.append(f)
            g = I1[b+x]
            if g == f:
                g = I2[b+x]
            if g < 0:
                break
            f = g
            x = U[f]+V[f]-x
        p = len(P)
        P.append([])
        P[p] = [newchunk(s[i:i+B], p) for i in range(0, len(s), B)]
    def seam(Q, i):
        if 0 < i < len(Q):
            a = Q[i-1]; b = Q[i]
            x = X[a]; y = X[b]
            if len(x)+len(y) <= B:
                if len(x) >= len(y):
                    for e in y:
                        ch[e] = a
                    x += y
                    S[a] += S[b]; X[b] = None
                    del Q[i]
                else:
                    for e in x:
                        ch[e] = b
                    x += y
                    X[b] = x
                    S[b] += S[a]; X[a] = None
                    del Q[i-1]
    def cut(e):
        c = ch[e]; p = po[c]; Q = P[p]; x = X[c]
        i = Q.index(c); j = x.index(e)
        S[c] -= val[e]
        k = len(x)
        if k == 1:
            X[c] = None
            left = Q[:i]; right = Q[i+1:]
        elif j == 0:
            del x[0]
            left = Q[:i]; right = Q[i:]
        elif j == k-1:
            x.pop()
            left = Q[:i+1]; right = Q[i+1:]
        elif 2*j < k:
            y = x[:j]
            d = newchunk(y, p)
            S[c] -= S[d]
            del x[:j+1]
            left = Q[:i]; left.append(d); right = Q[i:]
        else:
            y = x[j+1:]
            d = newchunk(y, p)
            S[c] -= S[d]
            del x[j:]
            left = Q[:i+1]; right = Q[i+1:]; right.insert(0, d)
        if not left or not right:
            P[p] = left or right
            return
        q = len(P)
        if len(left) > len(right):
            P[p] = left; P.append(right)
            for c in right:
                po[c] = q
        else:
            P[p] = right; P.append(left)
            for c in left:
                po[c] = q
        seam(left, len(left)-1)
        seam(right, 1)
    def rev(Q):
        Q.reverse()
        for c in Q:
            X[c].reverse()
    def join(e, f, g):
        if f < 0:
            f, g = g, f
        if f < 0:
            p = len(P)
            P.append([])
            P[p].append(newchunk([e], p))
            return
        p = po[ch[f]]; Q = P[p]
        tail = X[Q[-1]][-1] == f
        c = Q[-1] if tail else Q[0]
        x = X[c]
        if len(x) < B:
            if tail:
                x.append(e)
            else:
                x.insert(0, e)
            ch[e] = c; S[c] += val[e]
        else:
            c = newchunk([e], p)
            if tail:
                Q.append(c)
            else:
                Q.insert(0, c)
        if g < 0:
            return
        r = po[ch[g]]; R = P[r]
        gt = X[R[-1]][-1] == g
        if tail == gt:
            if len(Q) < len(R):
                rev(Q); tail = not tail
            else:
                rev(R)
        if len(Q) >= len(R):
            for c in R:
                po[c] = p
            P[r] = None
            if tail:
                i = len(Q)
                Q += R
            else:
                i = len(R)
                Q[:0] = R
            seam(Q, i)
        else:
            for c in Q:
                po[c] = r
            P[p] = None
            if tail:
                i = len(Q)
                R[:0] = Q
            else:
                i = len(R)
                R += Q
            seam(R, i)
    out = []
    p = 4+3*L
    Sg = S.__getitem__
    for _ in range(T):
        t = D[p]; u = D[p+1]; v = D[p+2]; a = D[p+3]; p += 4
        if t == 3:
            b = a*n
            e = I1[b+u]; f = I1[b+v]
            if u == v:
                out.append("0 security devices placed")
                continue
            if e < 0 or f < 0:
                out.append("No connection")
                continue
            c = ch[e]; d = ch[f]
            q = po[c]
            if q != po[d]:
                out.append("No connection")
                continue
            Q = P[q]
            e2 = I2[b+u]
            i = Q.index(c); x = X[c]
            j = x.index(e)
            if e2 >= 0:
                c2 = ch[e2]
                if c2 == c:
                    k = x.index(e2)
                    if k > j:
                        j = k
                else:
                    k = Q.index(c2)
                    if k > i:
                        i = k; j = X[c2].index(e2)
            elif i or j:
                j += 1
            elif len(x) == 1 and len(Q) == 1:
                out.append("%d security devices placed" % S[c])
                continue
            f2 = I2[b+v]
            k = Q.index(d); y = X[d]
            l = y.index(f)
            if f2 >= 0:
                c2 = ch[f2]
                if c2 == d:
                    m = y.index(f2)
                    if m > l:
                        l = m
                else:
                    m = Q.index(c2)
                    if m > k:
                        k = m; l = X[c2].index(f2)
            elif k or l:
                l += 1
            if i > k or (i == k and j > l):
                i, j, k, l = k, l, i, j
            if i == k:
                s = sum(map(vg, X[Q[i]][j:l]))
            else:
                s = sum(map(Sg, Q[i:k]))-sum(map(vg, X[Q[i]][:j]))+sum(map(vg, X[Q[k]][:l]))
            out.append("%d security devices placed" % s)
        elif t == 2:
            e = E[u*n+v]
            S[ch[e]] += a-val[e]
            val[e] = a
        else:
            e = E.get(u*n+v, -1)
            if e < 0:
                out.append("Wrong link")
                continue
            o = own[e]
            if o == a:
                out.append("Already controlled link")
                continue
            b = a*n
            if I2[b+u] >= 0 or I2[b+v] >= 0:
                out.append("Server overload")
                continue
            f = I1[b+u]; g = I1[b+v]
            if f >= 0 and g >= 0 and po[ch[f]] == po[ch[g]]:
                out.append("Network redundancy")
                continue
            out.append("Assignment done")
            cut(e)
            o *= n
            for k in (o+u, o+v):
                if I1[k] == e:
                    I1[k] = I2[k]
                I2[k] = -1
            own[e] = a
            for k in (b+u, b+v):
                if I1[k] < 0:
                    I1[k] = e
                else:
                    I2[k] = e
            join(e, f, g)
    print('\n'.join(out))
main()
