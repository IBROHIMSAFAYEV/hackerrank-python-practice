# HackerRank: HackerRank City

M = 10**9 + 7
input()
S = d = L = 0
n = 1
for a in map(int, input().split()):
    S2 = 4 * S + 12 * n * d + 16 * n * n * a + 8 * d + 12 * n * a + a
    d2 = 4 * d + (L + a) + (L + 2 * a) + n * (L + 2 * a) + 2 * n * (L + 3 * a)
    S, d, L, n = S2 % M, d2 % M, (2 * L + 3 * a) % M, (4 * n + 2) % M
print(S)
