# HackerRank: Count Palindromes
# https://www.hackerrank.com/challenges/count-palindromes/problem

import sys
from math import sqrt
def solve(K):
    n = int(sqrt(2 * K))
    while n * (n + 1) // 2 > K:
        n -= 1
    while (n + 1) * (n + 2) // 2 <= K:
        n += 1
    rem = K - n * (n + 1) // 2
    if rem == 0:
        return n
    rem -= 1
    S = [1]  # letters after the run of n zeros
    pos = n + 1
    starts = [n]
    while rem:
        cost = [1] * 26
        cost[S[-1]] += 1
        for s in starts:
            if s > 0:
                cost[S[s - 1 - n] if s - 1 >= n else 0] += 1
        c = 0
        while cost[c] > rem:
            c += 1
        rem -= cost[c]
        new = [pos]
        if S[-1] == c:
            new.append(pos - 1)
        for s in starts:
            if s > 0 and (S[s - 1 - n] if s - 1 >= n else 0) == c:
                new.append(s - 1)
        starts = new
        S.append(c)
        pos += 1
    return pos
data = list(map(int, sys.stdin.read().split()))
for k in data[1:data[0] + 1]:
    print(solve(k))
