# HackerRank: Equal

f = []
for x in range(1100):
    f.append(x // 5 + (x % 5) // 2 + (x % 5) % 2)
for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))
    m = min(a)
    print(min(sum(f[x - m + b] for x in a) for b in range(5)))
