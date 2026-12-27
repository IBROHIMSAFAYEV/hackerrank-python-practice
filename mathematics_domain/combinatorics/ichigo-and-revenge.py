# HackerRank: Ichigo and Revenge
# https://www.hackerrank.com/challenges/ichigo-and-revenge/problem

M = 10**9 + 7
F = [1] * 100010
for i in range(1, len(F)):
    F[i] = F[i-1] * i % M

def C(n, k):
    return F[n] * pow(F[k] * F[n-k], M-2, M) % M

for _ in range(int(input())):
    u, v, k, p = map(int, input().split())
    print((C(u*p, v*p) + C(u, v) * ((p if k == 0 else 0) - 1)) * pow(p, M-2, M) % M)
