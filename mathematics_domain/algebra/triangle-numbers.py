# HackerRank: Triangle Numbers
# https://www.hackerrank.com/challenges/triangle-numbers/problem

for _ in range(int(input())):
    n = int(input())
    if n < 3:
        print(-1)
    elif n % 2:
        print(2)
    elif n % 4 == 0:
        print(3)
    else:
        print(4)
