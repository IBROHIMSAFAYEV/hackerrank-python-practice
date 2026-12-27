# HackerRank: Sum of the Maximums

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
from bisect import bisect_left
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, m = d[0], d[1]
    a = d[2:2+n]
    # f[r] = sum of max(l..r) over l<=r, F = prefix sums; g, G the mirrored versions
    f = [0] * (n + 1); F = [0] * (n + 1)
    st = []
    q = [[] for _ in range(n)]
    ql = d[2+n:2+n+2*m:2]; qr = d[3+n:2+n+2*m:2]
    for i in range(m):
        q[qr[i]-1].append(i)
    pos = [0] * m
    for r in range(n):
        x = a[r]
        while st and a[st[-1]] <= x:
            st.pop()
        j = st[-1] if st else -1
        f[r] = x * (r - j) + (f[j] if j >= 0 else 0)
        F[r] = f[r] + (F[r-1] if r else 0)
        st.append(r)
        for i in q[r]:
            pos[i] = st[bisect_left(st, ql[i] - 1)]
    g = [0] * (n + 1); G = [0] * (n + 1)
    st = []
    for l in range(n - 1, -1, -1):
        x = a[l]
        while st and a[st[-1]] <= x:
            st.pop()
        j = st[-1] if st else n
        g[l] = x * (j - l) + g[j]
        G[l] = g[l] + G[l+1]
        st.append(l)
    out = []
    for i in range(m):
        l = ql[i] - 1; r = qr[i] - 1; p = pos[i]
        out.append(a[p] * (p - l + 1) * (r - p + 1) + F[r] - F[p] - f[p] * (r - p) + G[l] - G[p] - g[p] * (p - l))
    OUT(chr(10).join(map(str, out)))
main()
