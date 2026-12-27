# HackerRank: Divisor Exploration II
# https://www.hackerrank.com/challenges/divisor-exploration-2/problem

def main():
    M = 10**9 + 7
    Q = [tuple(map(int, input().split())) for _ in range(int(input()))]
    K = max(q[0] for q in Q)
    N = 1300000
    s = bytearray([1]) * N
    P = []
    for i in range(2, N):
        if s[i]:
            P.append(i)
            if len(P) == K:
                break
            if i * i < N:
                s[i * i::i] = bytes(len(range(i * i, N, i)))
    inv = [0, 1]
    for i in range(2, P[-1]):
        inv.append((M - M // i) * inv[M % i] % M)
    I2 = [inv[p - 1] * inv[p - 1] % M for p in P]
    W = [pow(P[i], i + 3, M) for i in range(K)]
    for m, a in Q:
        res = 1
        for i in range(m):
            p = P[i]
            r = W[i]
            b = p
            x = a
            while x:
                if x & 1:
                    r = r * b % M
                b = b * b % M
                x >>= 1
            # r = p^(e+2), e = exponent of p in n; sum = (p^(e+2) - p - (e+1)(p-1)) / (p-1)^2
            res = res * ((r - p - (a + i + 2) * (p - 1)) % M) % M * I2[i] % M
        print(res)
main()
