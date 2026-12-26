# HackerRank: The Longest Common Subsequence

n, m = map(int, input().split())
a = input().split()
b = input().split()
d = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n - 1, -1, -1):
    for j in range(m - 1, -1, -1):
        d[i][j] = d[i + 1][j + 1] + 1 if a[i] == b[j] else max(d[i + 1][j], d[i][j + 1])
i = j = 0
res = []
while i < n and j < m:
    if a[i] == b[j]:
        res.append(a[i])
        i += 1
        j += 1
    elif d[i + 1][j] >= d[i][j + 1]:
        i += 1
    else:
        j += 1
print(*res)
