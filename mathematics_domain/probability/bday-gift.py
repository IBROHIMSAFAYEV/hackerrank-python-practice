# HackerRank: B'day Gift
# https://www.hackerrank.com/challenges/bday-gift/problem

n = int(input())
s = sum(int(input()) for _ in range(n))
print("%d.%d" % (s // 2, 5 * (s % 2)))
