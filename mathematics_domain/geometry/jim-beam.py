# HackerRank: Jim Beam
# https://www.hackerrank.com/challenges/jim-beam/problem

def sg(v):
    return (v > 0) - (v < 0)
def cr(a, b, c):
    return sg((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))
def on(a, b, c):
    return cr(a, b, c) == 0 and min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
for _ in range(int(input())):
    v = list(map(int, input().split()))
    p, q, m, o = tuple(v[:2]), tuple(v[2:4]), tuple(v[4:6]), (0, 0)
    hit = cr(p, q, o)*cr(p, q, m) < 0 and cr(o, m, p)*cr(o, m, q) < 0
    hit = hit or on(p, q, o) or on(p, q, m) or on(o, m, p) or on(o, m, q)
    print("NO" if hit else "YES")
