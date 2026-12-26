# HackerRank: Pairs

n, k = map(int, input().split())
s = set(map(int, input().split()))
print(sum(v + k in s for v in s))
