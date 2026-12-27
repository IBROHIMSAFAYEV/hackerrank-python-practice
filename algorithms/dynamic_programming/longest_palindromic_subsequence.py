# HackerRank: Longest Palindromic Subsequence

import sys
def solve(n, k, s):
    if k == 0:
        return 26*(n+1)
    if k > 2:
        return 0
    a = [ord(c)-97 for c in s]
    O = [[0]*(n+2)]
    for p in range(1, n+1):
        c = a[p-1]; u = O[-1]; v = [0]*(n+2)
        x = 0
        for r in range(n-1, -1, -1):
            if a[r] == c:
                x = u[r+1]+1
            elif u[r] > x:
                x = u[r]
            v[r] = x
        O.append(v)
    L = O[n][0]
    T = L+k-2
    M = [0]*(n+1)
    for p in range(n+1):
        if 2*O[p][p]+1 >= L+k:
            M[p] = (1 << 26)-1
    I = [0]*(n+1)
    for l in range(n, -1, -1):
        if l < n:
            c = a[l]
            x = 1
            I[l] = 0
            d = I[l+1]
            I[l+1] = 1
            for e in range(l+1, n):
                y = I[e+1]
                if a[e] == c:
                    x = d+2
                elif y > x:
                    x = y
                I[e+1] = x
                d = y
        o = O[l]
        m = M[l]
        for e in range(l, n):
            if I[e]+2*o[e+1] >= T:
                m |= 1 << a[e]
        M[l] = m
        if l:
            o = O[l-1]
            b = 1 << a[l-1]
            for e in range(l, n+1):
                if I[e]+2*o[e] >= T:
                    M[e] |= b
    return sum(bin(m).count('1') for m in M)
def main():
    D = sys.stdin.read().split()
    for t in range(int(D[0])):
        print(solve(int(D[3*t+1]), int(D[3*t+2]), D[3*t+3]))
main()
