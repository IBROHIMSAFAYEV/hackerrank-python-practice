# HackerRank: Suffix Rotation

import sys, os
def solve(s):
    n = len(s)
    state = {0: 0}    # position where the unsorted suffix starts -> moves
    ring = list(range(n))
    for c in sorted(set(s)):
        m = len(ring)
        isc = [s[p] == c for p in ring]
        if all(isc):
            return min(state.values())
        starts = [i for i in range(m) if isc[i] and not isc[i - 1]]
        R = len(starts)
        ends = []
        for i in starts:
            j = i
            while isc[j]:
                j = (j + 1) % m
            ends.append(ring[j])
        runid = {i: r for r, i in enumerate(starts)}
        INF = 1 << 30
        mn = min(state.values())
        b1 = b2 = INF      # best and second best (different run) states standing at a run start
        r1 = -1
        nxt = {}
        j = 0
        for p in sorted(state):
            while j < m and ring[j] < p:
                j += 1
            i = j % m
            if i in runid:
                r = runid[i]
                v = state[p]
                if v < b1:
                    if r != r1:
                        b2 = b1
                    b1 = v
                    r1 = r
                elif r != r1 and v < b2:
                    b2 = v
        ns = {}
        for r in range(R):
            v = mn + R
            u = b1 if (r != r1 or R == 1) else b2
            v = min(v, u + R - 1)
            ns[ends[r]] = min(ns.get(ends[r], INF), v)
        state = ns
        ring = [p for p, z in zip(ring, isc) if not z]
    return min(state.values())
def main():
    d = sys.stdin.read().split()
    return '\n'.join(str(solve(s)) for s in d[1:1 + int(d[0])])
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
