# HackerRank: Chessboard Game, Again!

from functools import lru_cache

@lru_cache(None)
def g(x, y):
    s = set()
    for a, b in ((x - 2, y + 1), (x - 2, y - 1), (x + 1, y - 2), (x - 1, y - 2)):
        if 1 <= a <= 15 and 1 <= b <= 15:
            s.add(g(a, b))
    m = 0
    while m in s:
        m += 1
    return m

for _ in range(int(input())):
    r = 0
    for _ in range(int(input())):
        x, y = map(int, input().split())
        r ^= g(x, y)
    print('First' if r else 'Second')
