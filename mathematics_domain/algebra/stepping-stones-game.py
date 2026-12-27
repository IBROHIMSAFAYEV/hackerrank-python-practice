# HackerRank: Stepping Stones Game
# https://www.hackerrank.com/challenges/stepping-stones-game/problem

from math import isqrt
for _ in range(int(input())):
    n = int(input())
    k = (isqrt(8 * n + 1) - 1) // 2
    if k * (k + 1) // 2 == n:
        print("Go On Bob", k)
    else:
        print("Better Luck Next Time")
