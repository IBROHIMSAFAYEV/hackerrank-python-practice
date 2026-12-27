# HackerRank: Divisibility of Power
# https://www.hackerrank.com/challenges/divisibility-of-power/problem

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]
    A = D[:n + 1]
    def f(i, j, dep):
        if i > j or dep == 0:
            return 1
        a = A[i]
        if a == 1:
            return 1
        e = f(i + 1, j, dep - 1)
        if a == 0:
            return 1 if e == 0 else 0
        if a >= 64 and e:
            return 64
        return min(a ** e, 64)
    o = []
    for t in range(n + 2, n + 2 + 3 * D[n + 1], 3):
        i, j, x = D[t], D[t + 1], D[t + 2]
        o.append("Yes" if pow(A[i], f(i + 1, j, 7), x) == 0 else "No")
    print("\n".join(o))
main()
