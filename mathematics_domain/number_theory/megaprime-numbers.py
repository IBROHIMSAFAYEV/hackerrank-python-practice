# HackerRank: Megaprime Numbers
# https://www.hackerrank.com/challenges/megaprime-numbers/problem

from math import gcd
B = (2, 3, 5, 7, 11, 13, 17, 19)
Q = 1
for p in range(3, 200, 2):
    if all(p % d for d in range(3, int(p**.5) + 1, 2)):
        Q *= p
def prime(n):
    if n < 40000:
        return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))
    if gcd(n, Q) > 1:
        return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in B:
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
lo, hi = map(int, input().split())
c = 0
for L in range(1, 17):
    st = [(0, L)]
    while st:
        x, k = st.pop()
        w = 10 ** k
        if x * w > hi or x * w + w - 1 < lo:
            continue
        if k == 0:
            c += prime(x)
        else:
            for d in ((2, 3, 5, 7) if k > 1 or L == 1 else (3, 7)):
                st.append((x * 10 + d, k - 1))
print(c)
