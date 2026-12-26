# HackerRank: Fair Cut

n, k = map(int, input().split())
a = sorted(map(int, input().split()))
G = n - k
I = 10**20
# d[j]: min cost with j of the processed elements given to Li
d = [0] + [I] * k
for i in range(n):
    x = a[i]
    e = [I] * (k + 1)
    for j in range(max(0, i - G), min(i, k) + 1):
        c = d[j]
        if i - j < G:
            t = c + x * (2 * j - k)
            if t < e[j]:
                e[j] = t
        if j < k:
            e[j + 1] = c + x * (2 * (i - j) - G)
    d = e
print(d[k])
