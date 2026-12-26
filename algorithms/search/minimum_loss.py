# HackerRank: Minimum Loss

n = int(input())
p = list(map(int, input().split()))
order = sorted(range(n), key=p.__getitem__)
print(min(p[hi] - p[lo] for lo, hi in zip(order, order[1:]) if hi < lo))
