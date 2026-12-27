# HackerRank: Pythagorean Triple
# https://www.hackerrank.com/challenges/pythagorean-triple/problem

a = int(input())
if a % 2:
    print(a, (a * a - 1) // 2, (a * a + 1) // 2)
else:
    h = a // 2
    print(a, h * h - 1, h * h + 1)
