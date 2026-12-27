# HackerRank: Divisor Exploration 3
# https://www.hackerrank.com/challenges/divisor-exploration-3/problem

def main():
    M = 10**9 + 7
    P = [p for p in range(2, 8000) if all(p % d for d in range(2, int(p**.5) + 1))][:1000]
    N = 4000
    F = [1]
    for i in range(1, N):
        F.append(F[-1] * i % M)
    G = [pow(x, M - 2, M) for x in F]
    for _ in range(int(input())):
        m, a, d = map(int, input().split())
        c = [0 if d == 1 else F[e + d - 2] * G[e] % M * G[d - 2] % M for e in range(1, a + m + 1)]
        r = 1
        for i in range(m):
            p = P[i]
            f = 1
            for e in range(a + i + 1):
                f = (f * p + c[e]) % M
            r = r * f % M
        print(r)
main()
