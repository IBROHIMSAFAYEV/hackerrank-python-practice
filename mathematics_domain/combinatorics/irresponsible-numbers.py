# HackerRank: Irresponsible Numbers
# https://www.hackerrank.com/challenges/irresponsible-numbers/problem

import re
M = 10**9 + 7

def main():
    x, n = input().split()
    n = int(n)
    L = len(x)
    # responsible numbers look like [0-4]*9*
    F = S = v = 0
    ok = True
    p5 = 1
    g5 = 0       # 5 + 25 + ... + 5^L
    af = asum = 0
    for ch in x:
        d = ord(ch) - 48
        v = (v * 10 + d) % M
        p5 = p5 * 5 % M
        g5 += p5
        F = F * 5
        if ok:
            if d > 4:
                F += 5
                ok = False
            else:
                F += d
        F %= M
        S += F
    g5 %= M
    S %= M
    c, e = (F, S) if ok else (0, 0)
    # one more block: F' = p5*F + c ; S' = S + g5*F + e
    T = [[p5, 0, c], [g5, 1, e], [0, 0, 1]]

    def mul(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(3)) % M for j in range(3)] for i in range(3)]
    R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    k = n - 1
    while k:
        if k & 1:
            R = mul(R, T)
        T = mul(T, T)
        k >>= 1
    total = (R[1][0] * F + R[1][1] * S + R[1][2]) % M
    if n == 1:
        E = 1 if x.lstrip('01234').strip('9') == '' else 0
    else:
        E = 1 if ok or x.strip('9') == '' else 0
    # value of s
    q = pow(10, L, M)
    A = [[q, v], [0, 1]]
    a, b = 1, 0
    ta, tb = q, v
    k = n
    while k:
        if k & 1:
            a, b = a * ta % M, (a * tb + b) % M
        ta, tb = ta * ta % M, (ta * tb + tb) % M
        k >>= 1
    print((b - (total + E - 1)) % M)

main()
