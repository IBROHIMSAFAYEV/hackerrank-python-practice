# HackerRank: Rectangular Game
# https://www.hackerrank.com/challenges/rectangular-game/problem

p = [tuple(map(int, input().split())) for _ in range(int(input()))]
print(min(a for a, b in p) * min(b for a, b in p))
