# HackerRank: Swaps and Sum

import sys
from bisect import bisect_right
from itertools import accumulate
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]; q = D[1]
    A = D[2:n+2]
    no = (n+1)//2; ne = n//2
    G = A[::2]+A[1::2]
    pre = list(accumulate(G, initial=0))
    def fresh():
        return ([0], [0], [pre[no]]), ([0], [no], [pre[n]-pre[no]])
    ro, re = fresh()
    LO, LE = no, ne
    def split(rp, p, L):
        P, S, T = rp
        if p >= L:
            return len(P)
        i = bisect_right(P, p)-1
        k = p-P[i]
        if k == 0:
            return i
        s = S[i]
        x = pre[s+k]-pre[s]
        P.insert(i+1, p); S.insert(i+1, s+k); T.insert(i+1, T[i]-x)
        T[i] = x
        return i+1
    def query(rp, a, b):
        if a >= b:
            return 0
        P, S, T = rp
        i = bisect_right(P, a)-1
        b -= 1
        j = bisect_right(P, b)-1
        s = S[i]; e = S[j]
        return sum(T[i:j])+pre[e+b-P[j]+1]-pre[e]-pre[s+a-P[i]]+pre[s]
    out = []
    one = 1; neg = -1
    p = n+2
    for _ in range(q):
        l = D[p+1]; r = D[p+2]
        if D[p] == 1:
            m = (r-l+1)//2
            a = l//2
            b = (l-1)//2
            i = split(ro, a, LO); j = split(ro, a+m, LO)
            u = split(re, b, LE); v = split(re, b+m, LE)
            P1, S1, T1 = ro; P2, S2, T2 = re
            S1[i:j], S2[u:v] = S2[u:v], S1[i:j]
            T1[i:j], T2[u:v] = T2[u:v], T1[i:j]
            if a == b:
                P1[i:j], P2[u:v] = P2[u:v], P1[i:j]
            else:
                x = P1[i:j]
                P1[i:j] = list(map(one.__add__, P2[u:v]))
                P2[u:v] = list(map(neg.__add__, x))
            if len(P1)+len(P2) > 3000:
                N = []
                for (P, S, T), L in ((ro, LO), (re, LE)):
                    for k in range(len(P)):
                        e = P[k+1] if k+1 < len(P) else L
                        N += G[S[k]:S[k]+e-P[k]]
                G = N
                pre = list(accumulate(G, initial=0))
                ro, re = fresh()
        else:
            out.append(query(ro, l//2, (r+1)//2)+query(re, (l-1)//2, r//2))
        p += 3
    print('\n'.join(map(str, out)))
main()
