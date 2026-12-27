# HackerRank: Count Scorecards

MOD = 10 ** 9 + 7
C = [[1]]
for i in range(1, 41):
    p = C[-1]
    C.append([1] + [p[j] + p[j + 1] for j in range(i - 1)] + [1])

def solve(n, s):
    T = n * (n - 1) // 2
    fixed = [0] * n
    er = 0
    for v in s:
        if v < 0:
            er += 1
        else:
            fixed[v] += 1
    SB = 10
    fb = int.from_bytes
    dp = {0: 1}
    done = 0
    for v in range(n):
        done += fixed[v]
        nd = {}
        for e, w in dp.items():
            row = C[er - e]
            for x in range(er - e + 1):
                t = w * row[x] << (8 * SB * v * (x + fixed[v]))
                nd[e + x] = nd.get(e + x, 0) + t
        dp = {}
        for e, w in nd.items():
            k = done + e
            lo = k * (k - 1) // 2
            hi = T - (n - k) * (v + 1)
            if hi < lo:
                continue
            m = hi - lo + 1
            w = (w >> (8 * SB * lo)) & ((1 << (8 * SB * m)) - 1)
            if not w:
                continue
            b = w.to_bytes(SB * m, 'little')
            b = b''.join([(fb(b[i:i + SB], 'little') % MOD).to_bytes(SB, 'little') for i in range(0, SB * m, SB)])
            dp[e] = fb(b, 'little') << (8 * SB * lo)
        if not dp:
            return 0
    return (dp.get(er, 0) >> (8 * SB * T)) % MOD

memo = {}
for _ in range(int(input())):
    n = int(input())
    s = tuple(sorted(map(int, input().split())))
    if s not in memo:
        memo[s] = solve(n, s)
    print(memo[s])
