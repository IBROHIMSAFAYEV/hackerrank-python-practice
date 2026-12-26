# HackerRank: Polynomial Division

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, a, b, q = d[:4]
    c = d[4:4+n]
    M = 10**9 + 7
    x = (M - b) * pow(a, M - 2, M) % M   # the root of Q
    out = []
    p = 4 + n
    if x == 0:
        for _ in range(q):
            t, l, r = d[p:p+3]
            p += 3
            if t == 1:
                c[l] = r
            else:
                out.append('No' if c[l] % M else 'Yes')
    else:
        # P(root)=0 iff the sum of c[i]*root^i over the range is 0
        pw = [1] * n
        for i in range(1, n):
            pw[i] = pw[i-1] * x % M
        T = [0] * (n + 1)
        for i in range(n):
            T[i+1] = c[i] * pw[i] % M
        for i in range(1, n + 1):
            j = i + (i & -i)
            if j <= n:
                T[j] += T[i]
        for _ in range(q):
            t, l, r = d[p:p+3]
            p += 3
            if t == 1:
                v = (r - c[l]) * pw[l] % M
                c[l] = r
                l += 1
                while l <= n:
                    T[l] += v
                    l += l & -l
            else:
                s = 0
                r += 1
                while r:
                    s += T[r]
                    r &= r - 1
                while l:
                    s -= T[l]
                    l &= l - 1
                out.append('No' if s % M else 'Yes')
    OUT(chr(10).join(out))
main()
