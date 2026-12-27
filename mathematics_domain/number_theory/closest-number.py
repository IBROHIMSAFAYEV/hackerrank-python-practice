# HackerRank: Closest Number
# https://www.hackerrank.com/challenges/closest-number/problem

for _ in range(int(input())):
    a, b, x = map(int, input().split())
    if b < 0 and a > 1:
        print(0)
        continue
    v = 1 if a == 1 else a ** b
    lo = v // x * x
    print(lo if v - lo <= lo + x - v else lo + x)
