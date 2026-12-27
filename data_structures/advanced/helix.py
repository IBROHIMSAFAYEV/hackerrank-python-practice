# HackerRank: The crazy helix

import sys
from bisect import bisect_left, bisect_right
def main():
    D = sys.stdin.buffer.read().split()
    n = int(D[0]); q = int(D[1])
    B = list(range(1, n+1))
    pos = None
    A = [0]; Z = [n-1]; P = [0, n]
    C = [0]
    def split(p):
        i = bisect_left(P, p)
        if P[i] == p:
            return i
        i -= 1
        s = A[i]; e = Z[i]
        k = p-P[i]
        if s <= e:
            Z[i] = s+k-1
            A.insert(i+1, s+k); Z.insert(i+1, e)
            c = s+k
        else:
            Z[i] = s-k+1
            A.insert(i+1, s-k); Z.insert(i+1, e)
            c = s-k+1
        C.insert(bisect_left(C, c), c)
        P.insert(i+1, p)
        return i+1
    p = 2
    out = []
    for _ in range(q):
        t = D[p]
        if t == b'1':
            l = int(D[p+1])-1; r = int(D[p+2]); p += 3
            if l >= r:
                l, r = r-1, l+1
            i = split(l)
            j = split(r)
            X = A[i:j]; X.reverse()
            Y = Z[i:j]; Y.reverse()
            A[i:j] = Y; Z[i:j] = X
            X = P[i+1:j+1]; X.reverse()
            P[i:j] = map((l+r).__sub__, X)
            if len(A) > 1500:
                N = []
                for s, e in zip(A, Z):
                    if s <= e:
                        N += B[s:e+1]
                    else:
                        N += B[e:s+1][::-1]
                B = N
                pos = None
                A = [0]; Z = [n-1]; P = [0, n]; C = [0]
        elif t == b'2':
            x = int(D[p+1]); p += 2
            if pos is None:
                pos = [0]*(n+1)
                for i, y in enumerate(B):
                    pos[y] = i
            b = pos[x]
            c = C[bisect_right(C, b)-1]
            if c in A:
                i = A.index(c)
                if Z[i] < c:
                    i = Z.index(c)
            else:
                i = Z.index(c)
            out.append("element %d is at position %d" % (x, P[i]+abs(b-A[i])+1))
        else:
            x = int(D[p+1]); p += 2
            i = bisect_right(P, x-1)-1
            s = A[i]
            k = x-1-P[i]
            out.append("element at position %d is %d" % (x, B[s+k if s <= Z[i] else s-k]))
    print('\n'.join(out))
main()
