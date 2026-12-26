# HackerRank: Flipping the Matrix
for _ in range(int(input())):
    n = int(input())
    m = [list(map(int, input().split())) for _ in range(2 * n)]
    t = 0
    for i in range(n):
        a = m[i]
        b = m[2 * n - 1 - i]
        for j in range(n):
            k = 2 * n - 1 - j
            t += max(a[j], a[k], b[j], b[k])
    print(t)
