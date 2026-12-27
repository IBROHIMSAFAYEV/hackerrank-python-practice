# HackerRank: Dance Class
# https://www.hackerrank.com/challenges/dance-class/problem

def isqrt(n):
    x = int(n ** 0.5)
    while x * x > n:
        x -= 1
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x
for _ in range(int(input())):
    print("odd" if isqrt(int(input())) % 2 else "even")
