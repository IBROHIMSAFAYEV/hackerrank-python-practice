# HackerRank: The Simplest Sum
# https://www.hackerrank.com/challenges/the-simplest-sum/problem

import sys
def main():
    M = 10**9 + 7
    d = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for t in range(1, 3 * d[0] + 1, 3):
        k = d[t]
        a = d[t + 1]
        b = d[t + 2]
        i = 1
        f = 0
        while i <= a:
            f += i
            i = i * k + 1
        s = f * (b - a + 1)
        while i <= b:
            s += i * (b - i + 1)
            i = i * k + 1
        out.append(s % M)
    print("\n".join(map(str, out)))
main()
