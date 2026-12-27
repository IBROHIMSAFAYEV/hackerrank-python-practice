# HackerRank: Unfair Game

def greedy(s, top):
    cost = 0
    for b in range(top, -1, -1):
        c = 0
        for v in s:
            c ^= v >> b & 1
        if c:
            low = (1 << b) - 1
            best = -1
            for i, v in enumerate(s):
                if not v >> b & 1 and v & low > best:
                    best = v & low
                    j = i
            if best < 0:
                return None
            cost += (1 << b) - best
            s[j] += (1 << b) - best
    return cost

def solve(s):
    ans = greedy(s[:], 32)
    for b in range(32):
        t = s[:]
        low = (1 << b) - 1
        cand = sorted([(-(v & low), i) for i, v in enumerate(t) if not v >> b & 1])
        if len(cand) < 2:
            continue
        cost = 0
        for m, i in cand[:2]:
            cost += (1 << b) + m
            t[i] += (1 << b) + m
        r = greedy(t, 32)
        if r is not None and (ans is None or cost + r < ans):
            ans = cost + r
    return ans

for _ in range(int(input())):
    input()
    print(solve(list(map(int, input().split()))))
