# HackerRank: Sherlock and Cost

for _ in range(int(input())):
    n = int(input())
    b = list(map(int, input().split()))
    lo = hi = 0
    for i in range(1, n):
        lo, hi = max(lo, hi + b[i - 1] - 1), max(lo + b[i] - 1, hi + abs(b[i] - b[i - 1]))
    print(max(lo, hi))
