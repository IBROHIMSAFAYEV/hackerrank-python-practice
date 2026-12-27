# HackerRank: String Modification
# https://www.hackerrank.com/challenges/string-modification/problem

def main():
    P = 1000003
    n, k = map(int, input().split())
    s = input().strip()
    F = [1] * P
    for i in range(1, P):
        F[i] = F[i-1] * i % P
    I = [1] * P
    I[-1] = pow(F[-1], P-2, P)
    for i in range(P-1, 0, -1):
        I[i-1] = I[i] * i % P
    dp = [1]     # dp[j]: j letters (the lowest ones) already removed
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        m = s.count(ch)
        if not m:
            continue
        nd = dp + [0] * m
        for c in range(1, m + 1):
            for j in range(len(dp)):
                top = n - j - (c - 1) * k
                if top < c or n - j < c:
                    break
                t = top % P
                if t >= c:
                    nd[j+c] += dp[j] * F[t] % P * I[c] % P * I[t-c] % P
        dp = [x % P for x in nd]
    print(sum(dp) % P)
main()
