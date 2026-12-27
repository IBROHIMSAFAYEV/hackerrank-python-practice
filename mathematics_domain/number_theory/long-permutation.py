# HackerRank: Long Permutation
# https://www.hackerrank.com/challenges/long-permutation/problem

n, t = map(int, input().split())
p = [0] + list(map(int, input().split()))
o = 1
while True:
    q = p[o]
    if q == n or t == 1:
        print(t + q - 1)
        break
    t -= 1
    o = q + 1
