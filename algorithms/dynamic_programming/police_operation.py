# HackerRank: Police Operation

import sys, os
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, h = d[0], d[1]
    if n == 0:
        return 0
    # dp = min over j of best_before(j) + (x - x_j)^2 + h ; line j: slope -2*x_j, intercept best_before + x_j^2
    X = [0] * (n + 1)
    B = [0] * (n + 1)
    S = [0] * (n + 1)   # from which x this line beats its predecessor
    lo = 0
    hi = -1
    f = 0
    for i in range(2, n + 2):
        x = d[i]
        b = f + x * x
        while hi > lo:
            s = (b - B[hi]) // (2 * (x - X[hi])) + 1 if x != X[hi] else -1
            if s <= S[hi]:
                hi -= 1
            else:
                break
        if hi >= lo:
            s = (b - B[hi]) // (2 * (x - X[hi])) + 1 if x != X[hi] else 1 << 62
            if x == X[hi]:
                f = B[lo] + x * (x - 2 * X[lo]) + h
                continue
        else:
            s = -1
        hi += 1
        X[hi] = x
        B[hi] = b
        S[hi] = s
        while lo < hi and S[lo + 1] <= x:
            lo += 1
        f = B[lo] + x * (x - 2 * X[lo]) + h
    return f
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
