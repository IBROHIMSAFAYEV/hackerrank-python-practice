# HackerRank: Computer Virus
# https://www.hackerrank.com/challenges/demidenko-computer-virus/problem

import sys
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    q = d[0]
    mx = max(d[1:2 * q + 1:2]) + 1
    inv = [0, 1] + [0] * mx
    for i in range(2, mx + 1):
        inv[i] = (M - M // i) * inv[M % i] % M
    out = []
    for i in range(q):
        n = d[1 + 2 * i]
        t = d[2 + 2 * i] % M
        c = 1
        s = 1
        for k in range(min(n, t)):
            v = inv[k + 1]
            c = c * (n - k) % M * v % M * (t - k) % M * v % M * 2 % M
            s += c
        out.append(s % M)
    print("\n".join(map(str, out)))
main()
