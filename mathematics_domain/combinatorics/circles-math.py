# HackerRank: Circles Math
# https://www.hackerrank.com/challenges/circles-math/problem

def main():
    M = 10**9 + 7
    qs = [tuple(map(int, input().split())) for _ in range(int(input()))]
    S = max(q[0] for q in qs) + 2
    F = [1] * S
    D = [1] * S
    D[1] = 0
    for i in range(1, S):
        F[i] = F[i-1] * i % M
    for i in range(2, S):
        D[i] = (i - 1) * (D[i-1] + D[i-2]) % M
    I = [1] * S
    I[-1] = pow(F[-1], M-2, M)
    for i in range(S-1, 0, -1):
        I[i-1] = I[i] * i % M
    G = [D[i] * I[i] % M for i in range(S)]
    memo = {}
    for n, k in qs:
        if k == 1:
            print(0)
            continue
        if (n, k) not in memo:
            r = M - pow(k, M-2, M)
            pw = M - 1
            t = 0
            j = 0
            for x in range(n - k, -1, -k):
                j += 1
                pw = pw * r % M
                t += pw * I[j] % M * G[x] % M
            memo[n, k] = t % M * F[n] % M
        print(memo[n, k])
main()
