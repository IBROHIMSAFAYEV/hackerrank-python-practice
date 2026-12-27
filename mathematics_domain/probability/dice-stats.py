# HackerRank: Dice Stats
# https://www.hackerrank.com/challenges/dice-stats/problem

import sys
def main():
    d = sys.stdin.read().split()
    p = list(map(float, d[:6]))
    n = int(d[6])
    q = [1 / (1 - x) for x in p]
    R = range(6)
    def step(v):
        w = [v[i] * q[i] for i in R]
        t = sum(w)
        return [p[i] * (t - w[i]) for i in R]
    def add(P, A, B, c):
        # add value i+1, then recentre; c is the running mean
        A2 = [A[i] + (i + 1) * P[i] for i in R]
        B2 = [B[i] + 2 * (i + 1) * A[i] + (i + 1) ** 2 * P[i] for i in R]
        m = sum(A2)
        B3 = [B2[i] - 2 * m * A2[i] + m * m * P[i] for i in R]
        A3 = [A2[i] - m * P[i] for i in R]
        return A3, B3, c + m
    P = p[:]
    A, B, c = add(P, [0.0] * 6, [0.0] * 6, 0.0)
    for _ in range(n - 1):
        P = step(P)
        A, B, c = add(P, step(A), step(B), c)
    print("%.10f" % c)
    print("%.10f" % sum(B))
main()
