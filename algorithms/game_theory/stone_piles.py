# HackerRank: Stone Piles

N = 50
# S[s]: xors reachable by splitting s into distinct parts smaller than j
S = [set() for _ in range(N + 1)]
S[0].add(0)
g = [0] * (N + 1)
for j in range(1, N + 1):
    m = 0
    while m in S[j]:
        m += 1
    g[j] = m
    for s in range(N, j - 1, -1):
        S[s] |= {x ^ m for x in S[s - j]}
for _ in range(int(input())):
    input()
    x = 0
    for v in map(int, input().split()):
        x ^= g[v]
    print('ALICE' if x else 'BOB')
