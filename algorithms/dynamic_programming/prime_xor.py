# HackerRank: Prime XOR

M = 10**9 + 7
S = 8192
pr = [1] * S
pr[0] = pr[1] = 0
for i in range(2, 91):
    if pr[i]:
        for j in range(i * i, S, i):
            pr[j] = 0
b = 1
while b < S:
    for i in range(S):
        if not i & b:
            x, y = pr[i], pr[i | b]
            pr[i], pr[i | b] = x + y, x - y
    b *= 2
inv = pow(S, M - 2, M)
for _ in range(int(input())):
    input()
    cnt = [0] * S
    for x in map(int, input().split()):
        cnt[x] += 1
    # multiplicative Walsh-Hadamard transform of prod(e + o * x^v)
    P = [1] * S
    N = [1] * S
    for v in range(3500, 4501):
        e = cnt[v] // 2 + 1
        o = (cnt[v] + 1) // 2
        P[v] = e + o
        N[v] = e - o
    b = 1
    while b < S:
        for i in range(S):
            if not i & b:
                j = i | b
                p, q, r, s = P[i], P[j], N[i], N[j]
                P[i] = p * q % M
                N[i] = r * s % M
                P[j] = p * s % M
                N[j] = r * q % M
        b *= 2
    print(sum(x * y for x, y in zip(P, pr)) * inv % M)
