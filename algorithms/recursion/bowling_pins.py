# HackerRank: Bowling Pins

g = [0]
for n in range(1, 301):
    s = set()
    for t in (1, 2):
        for a in range(n - t + 1):
            s.add(g[a] ^ g[n - t - a])
    m = 0
    while m in s:
        m += 1
    g.append(m)
for _ in range(int(input())):
    input()
    x = 0
    for part in input().strip().split('X'):
        x ^= g[len(part)]
    print('WIN' if x else 'LOSE')
