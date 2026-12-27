# HackerRank: Find the Point
# https://www.hackerrank.com/challenges/find-point/problem

points = int(input())
for _ in range(points):
    px, py, qx, qy = map(int, input().split())
    rx = 2*qx - px
    ry = 2*qy - py
    print(rx, ry)
