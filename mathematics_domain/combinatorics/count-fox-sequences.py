# HackerRank: Count Fox Sequences
# https://www.hackerrank.com/challenges/count-fox-sequences/problem

def main():
    M = 10**9 + 7
    S = 200010
    F = [1] * S
    for i in range(1, S):
        F[i] = F[i-1] * i % M
    I = [1] * S
    I[-1] = pow(F[-1], M-2, M)
    for i in range(S-1, 0, -1):
        I[i-1] = I[i] * i % M
    for _ in range(int(input())):
        n, lo, hi = map(int, input().split())
        m = hi - lo + 1
        if m == 1:
            print(1)
            continue
        # one value has frequency f; the other m-1 values have frequency < f
        A = [F[t+m-2] * I[t] % M * I[m-2] % M for t in range(n + 1)]
        B = [F[m-1] * I[j] % M * I[m-1-j] % M for j in range(min(m-1, n) + 1)]
        for j in range(1, len(B), 2):
            B[j] = M - B[j]
        tot = 0
        for f in range(1, n + 1):
            r = n - f
            j = 0
            while r >= 0 and j < m:
                tot += A[r] * B[j] % M
                r -= f
                j += 1
        print(tot % M * m % M)
main()
