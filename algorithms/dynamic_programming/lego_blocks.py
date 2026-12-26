# HackerRank: Lego Blocks

M = 10**9 + 7
r = [1, 1, 2, 4]
while len(r) < 1001:
    r.append(sum(r[-4:]) % M)
for _ in range(int(input())):
    n, m = map(int, input().split())
    t = [pow(x, n, M) for x in r[:m + 1]]
    s = [0] * (m + 1)
    s[1] = 1
    for i in range(2, m + 1):
        q = t[i]
        for j in range(1, i):
            q = (q - s[j] * t[i - j]) % M
        s[i] = q
    print(s[m])
