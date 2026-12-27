# HackerRank: Alien Flowers
# https://www.hackerrank.com/challenges/alien-flowers/problem

M = 10**9 + 7
A, B, C, D = map(int, input().split())
F = [1] * 400010
for i in range(1, len(F)):
    F[i] = F[i-1] * i % M

def binom(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    return F[n] * pow(F[k] * F[n-k], M-2, M) % M

def runs(extra, r):
    # distribute `extra` repeated pairs among r runs
    if r == 0:
        return 1 if extra == 0 else 0
    return binom(extra + r - 1, r - 1)

if abs(B - D) > 1:
    print(0)
elif B == D:
    print((runs(A, B+1) * runs(C, B) + runs(A, B) * runs(C, B+1)) % M)
else:
    r = max(B, D)
    print(runs(A, r) * runs(C, r) % M)
