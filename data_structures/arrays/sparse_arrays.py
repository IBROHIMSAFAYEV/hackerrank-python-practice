# HackerRank: Sparse Arrays

from collections import Counter
C = Counter(input().strip() for _ in range(int(input())))
for _ in range(int(input())):
    print(C[input().strip()])
