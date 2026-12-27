# HackerRank: Order of Prime in Factorial
# https://www.hackerrank.com/challenges/order-of-prime-in-factorial/problem

import sys
def main():
    d = list(map(int, sys.stdin.read().split()))
    out = []
    for i in range(d[0]):
        p = d[1 + 2 * i]
        X = d[2 + 2 * i] + 1
        q, r = divmod(X, p)
        h, l = divmod(q, p)
        s = 0
        t = h
        while t:
            s += t % p
            t //= p
        c = h + (1 if (-s) % p < l else 0)
        ans = c * p
        if (s + l) % p == 0:
            ans += r
        out.append(ans - 1)
    print("\n".join(map(str, out)))
main()
