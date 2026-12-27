# HackerRank: Wet Shark and 42
# https://www.hackerrank.com/challenges/wet-shark-and-42/problem

for _ in range(int(input())):
    s = int(input())
    print(2 * (s + (s - 1) // 20) % (10**9 + 7))
