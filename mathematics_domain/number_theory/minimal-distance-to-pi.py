# HackerRank: Minimal Distance to Pi
# https://www.hackerrank.com/challenges/minimal-distance-to-pi/problem

L, R = map(int, input().split())
P = 3141592653589793238462643383279502884197169399375105820974944
S = 10 ** 60
# one-sided best approximations (Stern-Brocot walk)
lo = (3, 1)
hi = (4, 1)
low = [lo]
high = [hi]
while True:
    p = lo[0] + hi[0]
    q = lo[1] + hi[1]
    if q > R:
        break
    if p * S > q * P:
        hi = (p, q)
        high.append(hi)
    else:
        lo = (p, q)
        low.append(lo)
best = None
for sg, steps in ((1, high), (-1, low)):
    d = R
    n = d * P // S + (1 if sg == 1 else 0)
    def upd():
        global best
        e = sg * (n * S - d * P)
        if best is None or e * best[1] < best[0] * d or (e * best[1] == best[0] * d and d < best[1]):
            best = (e, d, n)
    upd()
    for p, q in steps:
        dl = sg * (p * S - q * P)
        e = sg * (n * S - d * P)
        k = min(e // dl, (d - L) // q)
        # d must stay positive
        if k > 0:
            d -= q
            n -= p
            upd()
            d -= q * (k - 1)
            n -= p * (k - 1)
            upd()
print("%d/%d" % (best[2], best[1]))
