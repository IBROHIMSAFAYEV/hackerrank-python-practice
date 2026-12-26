# HackerRank: Triplets

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]; a = D[1:n+1]
    n = len(a)
    V = {v: i+1 for i, v in enumerate(sorted(set(a)))}
    m = len(V)
    a = [V[x] for x in a]
    def go(b):
        bit = [0]*(m+1); seen = [0]*(m+1); res = []
        for v in b:
            i = v-1; s = 0
            while i:
                s += bit[i]; i &= i-1
            res.append(s)
            if not seen[v]:
                seen[v] = 1
                i = v
                while i <= m:
                    bit[i] += 1; i += i & -i
        return res
    L = go(a)
    R = go([m+1-x for x in reversed(a)])[::-1]
    first = [-1]*(m+1)
    ans = 0
    for i, v in enumerate(a):
        ans += L[i]*R[i]
        if first[v] >= 0:
            ans -= L[first[v]]*R[i]
        else:
            first[v] = i
    print(ans)
main()
