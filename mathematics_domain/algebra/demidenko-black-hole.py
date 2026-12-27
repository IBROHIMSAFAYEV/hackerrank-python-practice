# HackerRank: Black Hole
# https://www.hackerrank.com/challenges/demidenko-black-hole/problem

import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 4*d[0]+1, 4):
        n, a, b, M = d[i:i+4]
        b %= M
        while b < 2:
            b += M
        c = b - 1
        md = M * c**(a+1)
        X = pow(b, n+1, md)
        U = (X - 1) % md // c
        if a == 0:
            out.append(U % M); continue
        T = [1]
        for r in range(1, a+1):
            T.append(0)
            T = [0] + [j*(T[j]+T[j-1]) % M for j in range(1, r+1)]
        res = 0
        C = 1
        for j in range(1, a+1):
            md //= c
            C = C*(n+2-j)//j
            U = (C*(X % md) - b*U) % md // c
            res += T[j]*(U % M)
        out.append(res % M)
    print("\n".join(map(str, out)))
main()
