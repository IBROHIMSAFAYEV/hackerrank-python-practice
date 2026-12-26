# HackerRank: Bonetrousle
def solve(n, k, b):
    lo = b * (b + 1) // 2
    d = k - b
    if n < lo or n > lo + b * d:
        return [-1]
    a = list(range(1, b + 1))
    rem = n - lo
    if rem == 0:
        return a
    q, r = divmod(rem, d)
    for i in range(b - q, b):
        a[i] += d
    if r:
        a[b - q - 1] += r
    return a

for _ in range(int(input())):
    n, k, b = map(int, input().split())
    print(*solve(n, k, b))
