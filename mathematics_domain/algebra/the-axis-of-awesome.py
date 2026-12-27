# HackerRank: The Axis of Awesome
# https://www.hackerrank.com/challenges/the-axis-of-awesome/problem

import sys
def main():
    d = list(map(int, sys.stdin.buffer.read().split()))
    q = 1
    for _ in range(d[0]):
        n = d[q]; q += 1
        X = d[q:q+3*n:3]; Y = d[q+1:q+3*n:3]; Z = d[q+2:q+3*n:3]; q += 3*n
        f = lambda u, v: sum(i*j for i, j in zip(u, v))
        a = f(X, X); b = f(Y, Y); c = f(Z, Z); g = f(X, Y); h = f(X, Z); k = f(Y, Z)
        t = a + b + c
        a, b, c, g, h, k = 3*a-t, 3*b-t, 3*c-t, 3*g, 3*h, 3*k
        s = a*a + b*b + c*c + 2*(g*g + h*h + k*k)
        det = a*(b*c - k*k) - g*(g*c - k*h) + h*(g*k - b*h)
        if s == 0:
            print(0)
        elif s**3 == 54*det*det and det < 0:
            print(1)
        else:
            print(2)
main()
