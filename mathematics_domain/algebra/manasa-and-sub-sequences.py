# HackerRank: Manasa and Sub-sequences
# https://www.hackerrank.com/challenges/manasa-and-sub-sequences/problem

M = 10**9 + 7
s = 0
p = 1
for ch in input().strip():
    s = (11 * s + int(ch) * p) % M
    p = p * 2 % M
print(s)
