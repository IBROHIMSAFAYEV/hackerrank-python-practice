# HackerRank: To Infinity and Beyond
# https://www.hackerrank.com/challenges/to-infinity-and-beyond/problem

import sys
def main():
    M = 10 ** 9 + 7
    d = list(map(int, sys.stdin.read().split()))
    t = d[0]
    q = [d[1 + 3 * i:4 + 3 * i] for i in range(t)]
    mx = max(min(a, b) for a, b, c in q) + 2
    inv = [0, 1] + [0] * mx
    for i in range(2, mx + 1):
        inv[i] = (M - M // i) * inv[M % i] % M
    for x, y, z in q:
        n = min(x, y)
        x %= M
        y %= M
        z = (z - 1) % M
        ans = 0
        cx = cy = cz = 1
        S = 0
        for j in range(n):
            S += cz
            if S >= M:
                S -= M
            v = inv[j + 1]
            cx = cx * ((x - j) % M) % M * v % M
            cy = cy * ((y - j) % M) % M * v % M
            cz = cz * ((z - j) % M) % M * v % M
            ans += S * cx % M * cy % M
        print(ans % M)
main()
