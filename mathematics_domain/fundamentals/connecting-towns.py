# HackerRank: Connecting Towns
# https://www.hackerrank.com/challenges/connecting-towns/problem

for _ in range(int(input())):
    input()
    r=1
    for v in map(int,input().split()):
        r=r*v%1234567
    print(r)
