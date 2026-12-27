# HackerRank: A Weird Function
# https://www.hackerrank.com/challenges/a-weird-function/problem

import sys
def main():
    N = 1414300
    ph = list(range(N + 2))
    for p in range(2, N + 2):
        if ph[p] == p:
            for k in range(p, N + 2, p):
                ph[k] -= ph[k] // p
    S = [0] * (N + 1)
    for j in range(1, N + 1):
        S[j] = S[j - 1] + (ph[j] * ph[(j + 1) // 2] if j & 1 else ph[j // 2] * ph[j + 1])
    def idx(x):
        k = int((2 * x) ** .5) + 2
        while k * (k + 1) // 2 > x:
            k -= 1
        return k
    D = list(map(int, sys.stdin.read().split()))
    o = []
    for t in range(D[0]):
        o.append(S[idx(D[2 + 2 * t])] - S[idx(D[1 + 2 * t] - 1)])
    print("\n".join(map(str, o)))
main()
