# HackerRank: Div and Span
# https://www.hackerrank.com/challenges/div-and-span/problem

M = 10**9 + 7
S = 200810
F = [1] * S
for i in range(1, S):
    F[i] = F[i-1] * i % M

def inv(x):
    return pow(x, M-2, M)

for _ in range(int(input())):
    X, Y = map(int, input().split())
    # Catalan(X) * X!  = (2X)!/(X+1)!
    a = F[2*X] * inv(F[X+1]) % M
    r = 2*X + 1
    t = 2*Y + r
    # [z^Y] C(z)^r * Y!
    b = r * inv(t) % M * F[t] % M * inv(F[t-Y]) % M
    print(a * b % M)
