# HackerRank: Little Gaurav and Sequence
# https://www.hackerrank.com/challenges/little-gaurav-and-sequence/problem

for _ in range(int(input())):
    n = int(input())
    L = n.bit_length()
    A = 2 + (4 if L > 1 else 0) + 6 * max(0, L - 2)
    # sum of 4^j for j = 0..n, last digit
    G = 1 + (n // 2) * 10 + (4 if n % 2 else 0)
    print(A * G % 10)
