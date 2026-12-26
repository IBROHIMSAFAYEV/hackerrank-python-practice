# HackerRank: Maximize It!

from itertools import product
K, M = map(int, input().split())
lists = [list(map(int, input().split()))[1:] for _ in range(K)]
max_val = 0
for combo in product(*lists):
    s = sum(x * x for x in combo) % M
    max_val = max(max_val, s)
print(max_val)
