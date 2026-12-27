# HackerRank: Largest Non-Coprime Submatrix
# https://www.hackerrank.com/challenges/largest-coprime-submatrix/problem

import sys
def main():
    data = list(map(int, sys.stdin.read().split()))
    n, m = data[0], data[1]
    def primes(x):
        r = []
        d = 2
        while d * d <= x:
            if x % d == 0:
                r.append(d)
                while x % d == 0:
                    x //= d
            d += 1
        if x > 1:
            r.append(x)
        return r
    memo = {}
    best = 0
    prev = {}
    for i in range(n):
        cur = {}
        for j in range(m):
            x = data[2 + i * m + j]
            if x not in memo:
                memo[x] = primes(x)
            for p in memo[x]:
                if p not in cur:
                    cur[p] = {}
                cur[p][j] = prev[p].get(j, 0) + 1 if p in prev else 1
        for p, row in cur.items():
            st = []
            last = -5
            for c, h in list(row.items()) + [(10**6, 0)]:
                if c != last + 1:
                    while st:
                        s, hh = st.pop()
                        best = max(best, hh * (last + 1 - s))
                start = c
                while st and st[-1][1] >= h:
                    s, hh = st.pop()
                    best = max(best, hh * (c - s))
                    start = s
                st.append((start, h))
                last = c
        prev = cur
    print(best)
main()
