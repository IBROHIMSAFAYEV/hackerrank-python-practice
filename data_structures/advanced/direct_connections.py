# HackerRank: Direct Connections

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def solve(x, p):
    n = len(x)
    o = sorted(range(n), key=x.__getitem__)
    rk = [0] * n
    for i, v in enumerate(o):
        rk[v] = i + 1
    C = [0] * (n + 1)
    S = [0] * (n + 1)
    tot = 0
    ans = 0
    k = 0
    # add cities by population; the current one is the maximum of every pair
    for i in sorted(range(n), key=p.__getitem__):
        a = x[i]
        j = rk[i]
        c = s = 0
        while j:
            c += C[j]; s += S[j]
            j &= j - 1
        ans = (ans + (a * (2 * c - k) - 2 * s + tot) * p[i]) % 1000000007
        j = rk[i]
        while j <= n:
            C[j] += 1; S[j] += a
            j += j & -j
        k += 1
        tot += a
    return ans
def main():
    I = sys.stdin.buffer.readline
    res = []
    for _ in range(int(I())):
        I()
        x = list(map(int, I().split()))
        p = list(map(int, I().split()))
        res.append(solve(x, p))
    OUT(chr(10).join(map(str, res)))
main()
