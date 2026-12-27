# HackerRank: Little Chammy's Huge Donation
# https://www.hackerrank.com/challenges/little-chammys-huge-donation/problem

from bisect import bisect_right
s = [0]
i = 1
while s[-1] <= 10 ** 16:
    s.append(s[-1] + i * i)
    i += 1
for _ in range(int(input())):
    print(bisect_right(s, int(input())) - 1)
