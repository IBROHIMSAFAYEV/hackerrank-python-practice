# HackerRank: Stone Division, Revisited

for _ in range(int(input())):
    n = int(input().split()[0])
    s = sorted(set(x for x in map(int, input().split()) if n % x == 0 and x != n))
    s.append(n)
    f = []
    for i, y in enumerate(s):
        best = 0
        for j in range(i):
            if y % s[j] == 0:
                v = 1 + (y // s[j]) * f[j]
                if v > best:
                    best = v
        f.append(best)
    print(f[-1])
