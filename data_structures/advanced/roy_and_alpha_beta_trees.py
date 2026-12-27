# HackerRank: Roy and alpha-beta trees

import sys
from operator import mul
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    M = 10**9+9
    C = [1]+[0]*200
    for i in range(1, 201):
        C[i] = sum(C[j]*C[i-1-j] for j in range(i)) % M
    p = 1
    for _ in range(D[0]):
        n = D[p]; al = D[p+1]; be = D[p+2]
        a = sorted(D[p+3:p+3+n]); p += 3+n
        EL = [[0]*(n+1) for _ in range(n+2)]; OL = [[0]*(n+1) for _ in range(n+2)]
        ER = [[0]*(n+1) for _ in range(n+2)]; OR = [[0]*(n+1) for _ in range(n+2)]
        for L in range(1, n+1):
            c = C[:L]; d = c[::-1]
            cc = list(map(mul, c, d))
            for l in range(n-L+1):
                r = l+L
                e = sum(map(mul, a[l:r], cc))+sum(map(mul, OL[l], d))+sum(map(mul, OR[r], d))
                o = sum(map(mul, EL[l], d))+sum(map(mul, ER[r], d))
                e %= M; o %= M
                EL[l][L] = ER[r][L] = e
                OL[l][L] = OR[r][L] = o
        print((EL[0][n]*al-OL[0][n]*be) % M)
main()
