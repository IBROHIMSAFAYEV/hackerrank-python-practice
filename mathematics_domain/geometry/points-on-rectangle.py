# HackerRank: Points on a Rectangle
# https://www.hackerrank.com/challenges/points-on-rectangle/problem

for _ in range(int(input())):
    p = [tuple(map(int, input().split())) for _ in range(int(input()))]
    X = [x for x, y in p]; Y = [y for x, y in p]
    ex = (min(X), max(X)); ey = (min(Y), max(Y))
    print("YES" if all(x in ex or y in ey for x, y in p) else "NO")
