# HackerRank: DefaultDict Tutorial

from collections import defaultdict
d = defaultdict(list)
n, m = map(int, input().split())
for i in range(1, n + 1):
    d[input()].append(i)
for _ in range(m):
    word = input()
    print(' '.join(map(str, d[word])) if word in d else -1)
