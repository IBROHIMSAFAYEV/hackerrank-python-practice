# HackerRank: Bear And Cryptography
# https://www.hackerrank.com/challenges/bear-and-cryptography/problem

from bisect import bisect_right
from math import sqrt
def isqrt(n):
    r = int(sqrt(n))
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r
R = 1000001
spf = [0] * (R + 1)
pr = []
for i in range(2, R + 1):
    if not spf[i]:
        spf[i] = i
        pr.append(i)
    s = spf[i]
    for p in pr:
        if p > s or p * i > R:
            break
        spf[p * i] = p
lists = [[] for _ in range(41)]  # m with d(m^2) = K
dsq = [1] * (R + 1)
lists[1].append(1)
for i in range(2, R + 1):
    p = spf[i]
    x = i
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    v = dsq[x] * (2 * e + 1)
    dsq[i] = v
    if v <= 40:
        lists[v].append(i)
def isp(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17):
        if n % p == 0:
            return n == p
    if n < 361:
        return True
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
W = 100000
def segment(hi, K):
    lo = max(1, hi - W + 1)
    rem = list(range(lo, hi + 1))
    cnt = [1] * (hi - lo + 1)
    for p in pr:
        if p * p > hi:
            break
        for j in range((-lo) % p, hi - lo + 1, p):
            x = rem[j] // p
            e = 2
            while x % p == 0:
                x //= p
                e += 1
            rem[j] = x
            cnt[j] *= e
    for j in range(hi - lo, -1, -1):
        c = cnt[j]
        if rem[j] > 1:
            c *= 2
        if c == K:
            return lo + j
    return -1
def solve(N, K):
    if K % 2:
        L = lists[K]
        i = bisect_right(L, isqrt(N))
        return L[i - 1] ** 2 if i else -1
    r = segment(N, K)
    if r > 0 or N <= W:
        return r
    if K % 4 == 0:
        hi = N - W
        while hi > 0:
            r = segment(hi, K)
            if r > 0:
                return r
            hi -= W
        return -1
    best = -1
    o = K // 2
    for a in range(1, o + 1):
        if o % a:
            continue
        L = lists[o // a]
        if a == 1:
            for m in L:
                q = N // (m * m)
                if q < 2:
                    break
                while q > 1 and (m % q == 0 or not isp(q)):
                    if q * m * m <= best:
                        break
                    q -= 1
                if q > 1 and m % q and isp(q):
                    best = max(best, q * m * m)
        else:
            for q in pr:
                Q = q ** (2 * a - 1)
                if Q > N:
                    break
                i = bisect_right(L, isqrt(N // Q)) - 1
                while i >= 0 and L[i] % q == 0:
                    i -= 1
                if i >= 0:
                    best = max(best, Q * L[i] ** 2)
    return best
for _ in range(int(input())):
    N, K = map(int, input().split())
    print(solve(N, K))
