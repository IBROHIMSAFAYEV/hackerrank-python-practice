# HackerRank: Tastes Like Winning

P = 10 ** 9 + 7

def falling(x, cnt):
    # x (x-1) ... (x-cnt+1) mod P
    r = 1
    for v in range(x, x - cnt, -1):
        r = r * v % P
    return r

n, m = map(int, input().split())
N = pow(2, m, P)
H = pow(2, m - 1, P) - 1
k = n // 2
perm = falling(N - 1, n)
c = falling(H, k) * falling(n, n - k) % P
if (k + n) % 2:
    c = -c
zero = (perm + (N - 1) * c) * pow(N, P - 2, P)
print((perm - zero) % P)
