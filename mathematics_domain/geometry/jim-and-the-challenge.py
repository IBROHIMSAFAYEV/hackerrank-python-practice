# HackerRank: Jim and the Challenge
# https://www.hackerrank.com/challenges/jim-and-the-challenge/problem

import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    n, k = d[:2]
    H = d[2:2 + n * (k + 1):k + 1]
    ans = 0
    for c in range(1, k + 1):
        X = d[2 + c:2 + n * (k + 1):k + 1]
        s = t = r = 0
        for x, h in sorted(zip(X, H)):
            r += h * (x * s - t)
            s += h
            t += h * x
        ans += r
    print(ans % 1000000009)
main()
