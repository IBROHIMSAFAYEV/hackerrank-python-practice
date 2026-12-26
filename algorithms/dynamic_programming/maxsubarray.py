# HackerRank: The Maximum Subarray

for _ in range(int(input())):
    input()
    a = list(map(int, input().split()))
    m = max(a)
    if m <= 0:
        print(m, m)
        continue
    b = c = 0
    for x in a:
        c = max(c + x, 0)
        b = max(b, c)
    print(b, sum(x for x in a if x > 0))
