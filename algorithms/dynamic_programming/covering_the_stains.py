# HackerRank: Covering the stains

import os, sys
from math import factorial
def solve():
    data = list(map(int, sys.stdin.read().split()))
    n, k = data[0], data[1]
    X, Y = data[2:2 + 2 * n:2], data[3:3 + 2 * n:2]
    if max(X) == min(X) or max(Y) == min(Y):
        return 0
    sides = [{i for i in range(n) if V[i] == f(V)} for V in (X, Y) for f in (min, max)]
    ans = 0
    for m in range(1, 16):
        u = len(set().union(*[sides[b] for b in range(4) if m >> b & 1]))
        if u <= k:
            w = factorial(n - u) // factorial(k - u) // factorial(n - k)
            ans += w if bin(m).count('1') % 2 else -w
    return ans % (10**9 + 7)
print(solve(), file=open(os.environ['OUTPUT_PATH'], 'w'))
