# HackerRank: Points in a Plane

M = 10**9 + 7

def solve(p):
    n = len(p)
    # through[i]: point masks of the lines through i and some later point
    through = []
    for i in range(n):
        s = set()
        for j in range(n):
            if j != i:
                dx = p[j][0] - p[i][0]
                dy = p[j][1] - p[i][1]
                s.add(sum(1 << k for k in range(n) if (p[k][0] - p[i][0]) * dy == (p[k][1] - p[i][1]) * dx))
        through.append(s)
    need = {0: 0}

    def turns(mask):
        if mask in need:
            return need[mask]
        low = mask & -mask
        if mask & (mask - 1) == 0:
            r = 1
        else:
            r = 99
            for L in through[low.bit_length() - 1]:
                if L & mask != low:
                    r = min(r, 1 + turns(mask & ~L))
        need[mask] = r
        return r

    memo = {}

    def ways(mask):
        # splits of mask into turns(mask) collinear groups
        if mask == 0:
            return 1
        if mask in memo:
            return memo[mask]
        t = turns(mask) - 1
        low = mask & -mask
        rest = mask ^ low
        r = ways(rest) if turns(rest) == t else 0
        for L in through[low.bit_length() - 1]:
            s = av = L & rest
            while s:
                q = rest ^ s
                if turns(q) == t:
                    r += ways(q)
                s = (s - 1) & av
        memo[mask] = r
        return r

    full = (1 << n) - 1
    t = turns(full)
    w = ways(full)
    for i in range(2, t + 1):
        w *= i
    return t, w % M

for _ in range(int(input())):
    print(*solve([tuple(map(int, input().split())) for _ in range(int(input()))]))
