# HackerRank: Grid Lines
# https://www.hackerrank.com/challenges/grid-lines/problem

def main():
    M = 10**9 + 7
    N, Q, K = map(int, input().split())
    S = max(N, Q) + 2
    F = [1] * S
    for i in range(1, S):
        F[i] = F[i-1] * i % M
    # W[g]: ways to choose the K-2 inner points among g-1
    W = [0] * S
    for g in range(1, S):
        if g - 1 >= K - 2:
            W[g] = F[g-1] * pow(F[K-2] * F[g-1-K+2], M-2, M) % M
    # Moebius: W[g] = sum of h[e] over e | g
    h = W[:]
    for e in range(1, S):
        for x in range(2*e, S, e):
            h[x] = (h[x] - h[e]) % M

    def mult(a, e):
        q = (a - 1) // e
        return a * q - e * q * (q + 1) // 2

    def f(a, b):
        # collinear K-subsets of an a x b lattice, by extreme points
        if a <= 0 or b <= 0:
            return 0
        t = 0
        for d in range(1, a):
            t += (a - d) * b * W[d]
        for d in range(1, b):
            t += (b - d) * a * W[d]
        for e in range(1, min(a, b)):
            t += 2 * h[e] * mult(a, e) * mult(b, e)
        return t
    print((f(N+1, Q+1) - f(N-1, Q-1)) % M)
main()
