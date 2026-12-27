# HackerRank: Constructing a Number
# https://www.hackerrank.com/challenges/constructing-a-number/problem

for _ in range(int(input())):
    input()
    print("Yes" if sum(map(int, input().replace(" ", ""))) % 3 == 0 else "No")
