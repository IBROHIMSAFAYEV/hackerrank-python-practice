# HackerRank: Fibonacci Finding (easy)
# https://www.hackerrank.com/challenges/fibonacci-finding-easy/problem

M = 10 ** 9 + 7
def fib(n):
    a, b = 0, 1
    for c in bin(n)[2:]:
        a, b = a * (2 * b - a) % M, (a * a + b * b) % M
        if c == "1":
            a, b = b, (a + b) % M
    return a, b
for _ in range(int(input())):
    a, b, n = map(int, input().split())
    if n == 0:
        print(a % M)
    else:
        x, y = fib(n - 1)
        print((a * x + b * y) % M)
