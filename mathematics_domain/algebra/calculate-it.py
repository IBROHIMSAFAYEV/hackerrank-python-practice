# HackerRank: Calculate It
# https://www.hackerrank.com/challenges/calculate-it/problem

k, x = map(int, input().split())
D = []
while x:
    D.append(x % k); x //= k
new = [1]  # Newton forward-difference coefficients
def ev(c, y):
    s = 0; b = 1
    for j, v in enumerate(c):
        s += v*b
        b = b*(y-j)//(j+1)
    return s
for c in D:
    n = len(new) + 1
    vals = []; s = 0
    for t in range(n):
        s += ev(new, k*t + c)
        vals.append(s)
    new = []
    while vals:
        new.append(vals[0])
        vals = [vals[i+1]-vals[i] for i in range(len(vals)-1)]
print(new[0])
