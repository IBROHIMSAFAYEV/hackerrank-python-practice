# HackerRank: K Factorization

from functools import lru_cache
n = int(input().split()[0])
A = sorted(map(int, input().split()))
INF = 10 ** 9

@lru_cache(None)
def d(r):
    if r == 1:
        return 0
    b = INF
    for a in A:
        if r % a == 0:
            b = min(b, 1 + d(r // a))
    return b

if d(n) >= INF:
    print(-1)
else:
    r = n
    out = [1]
    while r > 1:
        for a in A:
            if r % a == 0 and d(r // a) == d(r) - 1:
                r //= a
                out.append(out[-1] * a)
                break
    print(*out)
