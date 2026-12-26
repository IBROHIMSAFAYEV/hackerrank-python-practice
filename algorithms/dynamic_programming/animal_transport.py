# HackerRank: Animal Transport

def solve():
    m, n = map(int, input().split())
    T = input().split()
    S = list(map(int, input().split()))
    D = list(map(int, input().split()))
    at = [[] for _ in range(m + 1)]
    for t, s, d in zip(T, S, D):
        if s < d:
            at[d].append((t in 'DM', s))
    # For each group (E+C, D+M) keep start zoos p whose value
    # dp[p] + delivered(p..x) grows strictly with p, as differences.
    diff = [[0] * (m + 2) for _ in range(2)]
    link = [list(range(m + 3)) for _ in range(2)]
    top = [0, 0]
    res = []
    for x in range(1, m + 1):
        for g, s in at[x]:
            L = link[g]
            r = s + 1
            while L[r] != r:
                L[r] = L[L[r]]
                r = L[r]
            if r >= x:
                top[g] += 1
            else:
                diff[g][r] -= 1
                if diff[g][r] == 0:
                    L[r] = r + 1
        v = max(top)
        while len(res) < v:
            res.append(x)
        for g in (0, 1):
            if v > top[g]:
                diff[g][x] = v - top[g]
                top[g] = v
            else:
                link[g][x] = x + 1
    res += [-1] * (n - len(res))
    print(*res)

for _ in range(int(input())):
    solve()
