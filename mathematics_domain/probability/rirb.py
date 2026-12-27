# HackerRank: Rirb
# https://www.hackerrank.com/challenges/rirb/problem

def S(n):
    # total number of 1 bits in 0..n
    if n <= 0:
        return 0
    n += 1
    r = 0
    p = 1
    while p < n:
        r += n // (2 * p) * p + max(0, n % (2 * p) - p)
        p *= 2
    return r
for _ in range(int(input())):
    a, b = map(int, input().split())
    pr = 0.0
    tot = 0
    for L in range(a.bit_length(), b.bit_length() + 1):
        lo = max(a, 1 << (L - 1))
        hi = min(b, (1 << L) - 1)
        c = S(hi) - S(lo - 1)
        tot += c
        pr += c / L
    n = b - a + 1
    print("%.5f %.5f" % (pr / n, tot / n))
