# HackerRank: Little Panda Power
# https://www.hackerrank.com/challenges/littlepandapower/problem

for _ in range(int(input())):
    a, b, x = map(int, input().split())
    print(pow(a, b, x))
