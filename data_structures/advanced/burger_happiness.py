# HackerRank: Burger Happiness 

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]
    X = D[1::3]; A = D[2::3]; B = D[3::3]
    R = {x: i for i, x in enumerate(sorted(X[:n]))}
    N = 1
    while N < n:
        N *= 2
    I = -(1 << 60)
    s = [0]*(2*N)
    lo = [I]*(2*N)
    hi = [I]*(2*N)
    best = 0
    for i in range(n):
        x = R[X[i]]+N
        a = b = 0
        g = 0
        y = x
        while y > 1:
            z = y ^ 1
            if y & 1:
                v = lo[z]-a
                if v > g:
                    g = v
                a += s[z]
            else:
                v = hi[z]-b
                if v > g:
                    g = v
                b += s[z]
            y >>= 1
        g += A[i]
        if g > best:
            best = g
        s[x] = B[i]
        lo[x] = hi[x] = g-B[i]
        x >>= 1
        while x:
            l = 2*x; r = l+1
            s[x] = s[l]+s[r]
            u = lo[l]-s[r]; v = lo[r]
            lo[x] = u if u > v else v
            u = hi[r]-s[l]; v = hi[l]
            hi[x] = u if u > v else v
            x >>= 1
    print(best)
main()
