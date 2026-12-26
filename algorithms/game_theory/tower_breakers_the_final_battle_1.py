# HackerRank: Tower Breakers - The Final Battle!

from bisect import bisect_left
# M[c] = tallest tower that costs player 1 at most c coins
M = [1]
while M[-1] < 10 ** 18:
    c = len(M)
    t = 0
    k = 1
    while k * k <= c:
        t += M[c - k * k]
        k += 1
    M.append(t)
for _ in range(int(input())):
    print(bisect_left(M, int(input())))
