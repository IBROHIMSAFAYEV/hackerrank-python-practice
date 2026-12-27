# HackerRank: Manasa and Combinatorics
# https://www.hackerrank.com/challenges/manasa-and-combinatorics/problem

P = 99991
F = [1] * P
for i in range(1, P):
    F[i] = F[i-1] * i % P

def C(n, k):
    if k < 0 or k > n:
        return 0
    r = 1
    while n or k:
        a, b = n % P, k % P
        if b > a:
            return 0
        r = r * F[a] * pow(F[b] * F[a-b], P-2, P) % P
        n //= P
        k //= P
    return r

for _ in range(int(input())):
    n = int(input())
    print((C(3*n, n) - 2*C(3*n, n-1) + C(3*n, n-2)) % P)
