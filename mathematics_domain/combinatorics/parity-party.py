# HackerRank: Parity Party
# https://www.hackerrank.com/challenges/parity-party/problem

def main():
    P = 7340033
    n, a, b, c = map(int, input().split())
    N = a + b
    # f(z) = (z-1)^a (z+1)^b,  (z^2-1) f' = (a(z+1) + b(z-1)) f
    f = [0] * (N + 2)
    f[0] = P - 1 if a & 1 else 1
    inv = [0, 1] + [0] * (N + 1)
    for i in range(2, N + 2):
        inv[i] = (P - P // i) * inv[P % i] % P
    for i in range(N):
        t = (b - a) * f[i]
        if i:
            t += (i - 1 - N) * f[i-1]
        f[i+1] = t * inv[i+1] % P
    r = 0
    s = c - N
    for j in range(N + 1):
        if f[j]:
            r += f[j] * pow((s + 2*j) % P, n, P)
    print(r * pow(pow(2, N, P), P-2, P) % P)
main()
