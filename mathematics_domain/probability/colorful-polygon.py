# HackerRank: Colorful Polygon
# https://www.hackerrank.com/challenges/colorful-polygon/problem

import sys
def main():
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]
    a = d[1:n+1]
    p = 10 ** 9 + 7
    # longest distinct run starting at each position (circular)
    def runs(b, m):
        last = {}
        L = [0] * (m + 1)   # L[j]: smallest s with b[s..j-1] distinct
        s = 0
        for j in range(m):
            q = last.get(b[j], -1)
            if q >= s:
                s = q + 1
            last[b[j]] = j
            L[j+1] = s
        return L
    b = a + a
    L = runs(b, 2 * n)
    best = n; bi = 0
    r = 0
    for s in range(n):
        r = max(r, s)
        while r < s + n and L[r+1] <= s:
            r += 1
        if r - s < best:
            best = r - s; bi = s
    a = a[bi:] + a[:bi]
    b = a + a
    L = runs(b, 2 * n)
    ans = 0
    for f in range(min(best, n - 1) + 1):
        # S[t] = sum of dp[f..t-1]
        S = [0] * (n + 2)
        S[1] = 1
        t = 1
        c = 1
        for j in range(f + 1, f + n):
            lo = L[j] - 1 - f
            c += c - S[lo] if lo > 0 else c
            c %= p
            t += 1
            S[t] = c
        lo = L[f+n] - 1 - f
        if lo < 1:
            lo = 1
        if lo < n:
            # vertices with index >= n are the already erased-free prefix, limited to f..n-1
            pass
        ans += S[min(n, n - f)] - S[min(lo, n - f)]
    print(ans % p)
main()
