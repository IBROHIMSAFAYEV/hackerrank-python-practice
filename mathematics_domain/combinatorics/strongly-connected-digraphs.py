# HackerRank: Strongly Connected Digraphs
# https://www.hackerrank.com/challenges/strongly-connected-digraphs/problem

def main():
    M = 10**9 + 7
    q = [int(input()) for _ in range(int(input()))]
    n = max(q)
    F = [1] * (n + 1)
    for i in range(1, n + 1):
        F[i] = F[i-1] * i % M
    I = [pow(x, M-2, M) for x in F]
    E = [0] * (n + 1)
    S = [0] * (n + 1)
    for m in range(1, n + 1):
        b = pow(2, m - 1, M)
        w = 1
        e = 0
        for t in range(m - 1, 0, -1):
            w = w * b % M
            e += I[t] * I[m-t] % M * w % M * E[t]
        E[m] = (pow(2, m * (m - 1), M) - e % M * F[m]) % M
        s = 0
        for t in range(1, m):
            s += I[t-1] * I[m-t] % M * S[t] % M * E[m-t]
        S[m] = (E[m] + s % M * F[m-1]) % M
    print("\n".join(str(S[x]) for x in q))
main()
