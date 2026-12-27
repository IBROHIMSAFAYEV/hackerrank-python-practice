# HackerRank: Permutation Game

# sets of masks are stored as big integers, one bit per mask
memo = {}

def tables(n):
    if n not in memo:
        N = 1 << n
        full = (1 << N) - 1
        has = []
        for i in range(n):
            b = 1 << i
            has.append(full // ((1 << 2 * b) - 1) * (((1 << b) - 1) << b))
        layer = [1]
        for i in range(n):
            b = 1 << i
            nx = layer + [0]
            for c, v in enumerate(layer):
                nx[c + 1] |= v << b
            layer = nx
        memo[n] = has, [full ^ h for h in has], layer
    return memo[n]

def solve(a):
    n = len(a)
    has, hasnt, layer = tables(n)
    bad = 0
    for j in range(n):
        for i in range(j):
            if a[i] > a[j]:
                bad |= has[i] & has[j]
    win = 0
    for c in range(2, n + 1):
        lose = layer[c - 1] & ~win
        w = 0
        for i in range(n):
            w |= (lose & hasnt[i]) << (1 << i)
        win |= w & bad
    return win >> ((1 << n) - 1) & 1

for _ in range(int(input())):
    input()
    print('Alice' if solve(list(map(int, input().split()))) else 'Bob')
