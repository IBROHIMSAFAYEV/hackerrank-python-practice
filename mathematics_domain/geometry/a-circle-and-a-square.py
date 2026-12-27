# HackerRank: A Circle and a Square
# https://www.hackerrank.com/challenges/a-circle-and-a-square/problem

w, h = map(int, input().split())
cx, cy, r = map(int, input().split())
x1, y1, x3, y3 = map(int, input().split())
dx, dy = x3-x1, y3-y1
D = dx*dx + dy*dy
for y in range(h):
    s = ""
    for x in range(w):
        px, py = 2*x-x1-x3, 2*y-y1-y3
        ok = (x-cx)**2 + (y-cy)**2 <= r*r or abs(px*dx+py*dy) + abs(px*dy-py*dx) <= D
        s += "#" if ok else "."
    print(s)
