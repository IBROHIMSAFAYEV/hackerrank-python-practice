# HackerRank: Manasa loves Maths
# https://www.hackerrank.com/challenges/manasa-loves-maths/problem

from collections import Counter
for _ in range(int(input())):
    s = input().strip()
    L = min(3, len(s))
    c = Counter(s)
    ok = any(not (Counter(str(v).zfill(L)) - c) for v in range(0, 10 ** L, 8))
    print("YES" if ok else "NO")
