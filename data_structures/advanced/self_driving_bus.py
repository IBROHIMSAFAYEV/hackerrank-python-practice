# HackerRank: Self-Driving Bus

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n = d[0]
    low = [[] for _ in range(n)]
    for i in range(1, 2 * n - 1, 2):
        a = d[i] - 1; b = d[i+1] - 1
        if a < b:
            low[b].append(a)
        else:
            low[a].append(b)
    N = 1
    while N < n:
        N *= 2
    # nodes minus edges inside [l..r] is the suffix sum from l; it is 1 exactly for connected ranges
    S = [0] * (2 * N)
    M = [1 << 30] * (2 * N)
    C = [0] * (2 * N)
    ans = 0
    for r in range(n):
        i = N + r
        S[i] = M[i] = C[i] = 1
        ups = [i]
        for a in low[r]:
            i = N + a
            S[i] -= 1; M[i] -= 1
            ups.append(i)
        for i in ups:
            i >>= 1
            while i:
                x = 2 * i; y = x + 1
                s = S[y]
                S[i] = S[x] + s
                u = M[x] + s; v = M[y]
                if u < v:
                    M[i] = u; C[i] = C[x]
                elif u > v:
                    M[i] = v; C[i] = C[y]
                else:
                    M[i] = u; C[i] = C[x] + C[y]
                i >>= 1
        ans += C[1]
    OUT(ans)
main()
