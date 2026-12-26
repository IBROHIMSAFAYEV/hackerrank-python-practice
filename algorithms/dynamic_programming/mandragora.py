# HackerRank: Mandragora Forest

for _ in range(int(input())):
    n = int(input())
    a = sorted(map(int, input().split()), reverse=True)
    s = b = 0
    for i, x in enumerate(a):
        s += x
        b = max(b, s * (n - i))
    print(b)
