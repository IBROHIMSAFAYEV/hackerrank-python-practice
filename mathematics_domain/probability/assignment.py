# HackerRank: Assignment Problem
# https://www.hackerrank.com/challenges/assignment/problem

from fractions import Fraction
for _ in range(int(input())):
    M, N = map(int, input().split())
    H = [1]
    for s in range(1, M + 1):
        H.append(H[-1] * (N + s - 1) // s)
    C = [1]
    for j in range(1, M + 1):
        C.append(C[-1] * (N - j + 1) // j)
    tot = H[M]
    acc = 0
    for k in range(M):
        good = 0
        for j in range(M // (k + 1) + 1):
            t = C[j] * H[M - j * (k + 1)]
            good += -t if j & 1 else t
        acc += tot - good
    print("%.10f" % float(Fraction(acc, tot)))
