# HackerRank: Stone Division

from functools import lru_cache
n, m = map(int, input().split())
S = list(map(int, input().split()))

@lru_cache(None)
def win(n):
    for s in S:
        if n % s == 0 and s % 2 == 0:
            return True
    for s in S:
        if n % s == 0 and not win(n // s):
            return True
    return False

print('First' if win(n) else 'Second')
