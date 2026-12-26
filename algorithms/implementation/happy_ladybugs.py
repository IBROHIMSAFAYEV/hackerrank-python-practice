# HackerRank: Happy Ladybugs

from itertools import groupby
for _ in range(int(input())):
    input()
    s = input().strip()
    if '_' in s:
        ok = all(s.count(c) > 1 for c in set(s) if c != '_')
    else:
        ok = all(len(list(g)) > 1 for _k,g in groupby(s))
    print('YES' if ok else 'NO')
