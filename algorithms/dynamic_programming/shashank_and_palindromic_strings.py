# HackerRank: Shashank and the Palindromic Strings

from itertools import accumulate
from operator import sub
M = 10**9 + 7

def solve(A):
    # positions 1..N, sentinels 0 and N + 1 belong to the strings 0 and n + 1
    n = len(A)
    S = '.' + ''.join(A) + '.'
    T = len(S)
    sid = [0]
    start = [0]
    for k, a in enumerate(A, 1):
        start.append(len(sid))
        sid += [k] * len(a)
    start += [len(sid), len(sid) + 1, len(sid) + 1]
    sid.append(n + 1)
    pos = {}
    # Q[i][j]: sum of P[a][b] for a >= i, b < j, where P[a][b] counts the
    # palindromes whose outermost chosen pair inside is (a, b)
    Q = [None] * (T + 2)
    Q[T] = Q[T + 1] = [0] * (T + 1)
    for i in range(T - 1, -1, -1):
        x = sid[i]
        lst = pos.setdefault(S[i], [])
        row = [0] * T
        if lst:
            D = list(map(sub, Q[i + 1], Q[start[min(x + 2, n + 2)]]))
            for j in lst:
                y = sid[j]
                g = y - x
                w = D[j] - D[start[y - 1]] if y else D[j]
                if g < 2:
                    w += j - i
                elif g == 2:
                    w += start[y] - start[y - 1]
                row[j] = w % M
        lst.append(i)
        if i == 0:
            return row[T - 1]
        prev = Q[i + 1]
        Q[i] = [(u + v) % M for u, v in zip(prev, accumulate(row, initial=0))]

for _ in range(int(input())):
    print(solve([input().strip() for _ in range(int(input()))]))
