# HackerRank: Pair Sums

import os
def OUT(s):
    with open(os.environ['OUTPUT_PATH'], 'w') as f:
        f.write(str(s) + chr(10))
import sys
def run(A):
    # best (S_r-S_l)^2-(Q_r-Q_l) over subarrays with positive sum: a later start with a smaller
    # prefix sum always beats an earlier one, so starts form a stack with increasing prefix sums
    X = [0]; Y = [0]    # stack of prefix sums and S*S+Q
    s = q = 0
    best = 0
    for a in A:
        s += a
        q += a * a
        # maximise Y - 2*s*X over the stack hull
        lo = 0; hi = len(X) - 1
        t = 2 * s
        while lo < hi:
            m = (lo + hi) >> 1
            if Y[m+1] - Y[m] > t * (X[m+1] - X[m]):
                lo = m + 1
            else:
                hi = m
        v = s * s - q + Y[lo] - t * X[lo]
        if v > best:
            best = v
        while X and X[-1] >= s:
            X.pop(); Y.pop()
        y = s * s + q
        while len(X) > 1 and (Y[-1] - Y[-2]) * (s - X[-1]) < (y - Y[-1]) * (X[-1] - X[-2]):
            X.pop(); Y.pop()
        X.append(s); Y.append(y)
    return best
def main():
    A = list(map(int, sys.stdin.buffer.read().split()))[1:]
    OUT(max(run(A), run([-a for a in A])) // 2)
main()
