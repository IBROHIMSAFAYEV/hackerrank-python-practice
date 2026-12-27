# HackerRank: Sherlock and Pairs
# https://www.hackerrank.com/challenges/sherlock-and-pairs/problem

from collections import Counter
for _ in range(int(input())):
    input()
    print(sum(v*(v-1) for v in Counter(input().split()).values()))
