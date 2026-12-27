# HackerRank: Counting Equations
# https://www.hackerrank.com/challenges/counting-equations/problem

import sys
P = 10**9 + 7
sys.setrecursionlimit(10000)
def main():
    d = list(map(int, sys.stdin.read().split()))
    pos = 1
    for tc in range(1, d[0]+1):
        m, n, q, S, w = d[pos:pos+5]; pos += 5
        E = frozenset((d[pos+2*i], -d[pos+2*i+1]) for i in range(w)); pos += 2*w
        LIM = max(m, n) + 20
        qp = [1]*(LIM+1)
        for i in range(LIM):
            qp[i+1] = qp[i]*q % P
        F = [1]*(LIM+1); sf = [1]*(LIM+1)
        for i in range(1, LIM+1):
            F[i] = F[i-1]*(qp[i]-1) % P
            sf[i] = sf[i-1]*(1-qp[i]) % P
        IF = [1]*(LIM+1)
        IF[LIM] = pow(F[LIM], P-2, P)
        for i in range(LIM, 0, -1):
            IF[i-1] = IF[i]*(qp[i]-1) % P
        def gb(a, b):
            return F[a]*IF[b] % P*IF[a-b] % P if 0 <= b <= a else 0
        def dual(B, m, n, w, r):
            # number of rank r matrices with w cells forced to 0; B: rank dist. on those cells
            t = 0
            for s in range(r+1):
                x = sum(b*gb(n-j, s) for j, b in enumerate(B)) % P
                y = pow(q, m*s + (r-s)*(r-s-1)//2, P)*gb(n-s, n-r) % P
                t += -x*y if (r-s) & 1 else x*y
            return t*pow(q, -w % (P-1), P) % P
        memo = {}
        def add(A, B, c, sh):
            while len(A) < len(B)+sh:
                A.append(0)
            for i, x in enumerate(B):
                A[i+sh] = (A[i+sh] + x*c) % P
        def rec(E):
            if not E:
                return [1]
            if E in memo:
                return memo[E]
            adj = {}
            for a, b in E:
                adj.setdefault(a, set()).add(b)
                adj.setdefault(b, set()).add(a)
            v = next(iter(adj))
            seen = {v}; st = [v]
            while st:
                x = st.pop()
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y); st.append(y)
            if len(seen) < len(adj):
                A = rec(frozenset(e for e in E if e[0] in seen))
                B = rec(frozenset(e for e in E if e[0] not in seen))
                R = []
                for i, x in enumerate(A):
                    add(R, B, x, i)
                memo[E] = R
                return R
            i = min(sorted(adj), key=lambda x: len(adj[x]))
            deg = len(adj[i])
            def ed(a, b):
                return (a, b) if a > 0 else (b, a)
            if deg <= 2:
                js = sorted(adj[i], key=lambda x: (len(adj[x]), x))
                j1 = js[0]
                R = list(rec(E - {ed(i, j1)}))
                rem = frozenset(e for e in E if i not in e and j1 not in e)
                add(R, rec(rem), (q-1)*qp[len(adj[j1])-1], 1)
                if deg == 2:
                    j2 = js[1]
                    common = len((adj[j1] & adj[j2]) - {i})
                    E2 = rem | frozenset(ed(k, j2) for k in adj[j1] if k != i)
                    add(R, rec(E2), (q-1)*(q-1) % P*qp[common], 1)
            else:
                rows = sorted(x for x in adj if x > 0); cols = [x for x in adj if x < 0]
                C = frozenset((a, b) for a in rows for b in cols) - E
                B = rec(C)
                R = [dual(B, len(rows), len(cols), len(C), r) for r in range(min(len(rows), len(cols))+1)]
            memo[E] = R
            return R
        B = rec(E)
        while B and B[-1] == 0:
            B.pop()
        if S == 0:
            t = 0
            for s in range(n+1):
                x = sum(b*gb(n-j, s) for j, b in enumerate(B)) % P
                t += pow(q, (m+1)*s, P)*x % P*sf[n-s]
            t = t*pow(q, -w % (P-1), P) % P
            ans = (pow(q, m*n-w+m, P) - t) % P
        else:
            ans = 0
            for r in range(min(m, n)+1):
                if qp[n-r] == S:
                    ans = dual(B, m, n, w, r)*qp[r] % P
                    break
        print("Case #%d: %d" % (tc, ans))
main()
