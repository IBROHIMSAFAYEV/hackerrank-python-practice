# HackerRank: GCD mocktail
# https://www.hackerrank.com/challenges/gcd-mocktail/problem

import sys
def main():
    M = 30000001
    data = list(map(int, sys.stdin.read().split()))
    # Stirling numbers of the second kind, S_L(x) = sum_j S2(L,j) (x+1)_(j+1)/(j+1)
    S2 = [[0] * 102 for _ in range(101)]
    S2[0][0] = 1
    for i in range(1, 101):
        for j in range(1, i + 1):
            S2[i][j] = (S2[i - 1][j - 1] + j * S2[i - 1][j]) % M
    def inv(a):
        r0, r1, s0, s1 = M, a, 0, 1
        while r1:
            q = r0 // r1
            r0, r1 = r1, r0 - q * r1
            s0, s1 = s1, s0 - q * s1
        return s0 % M
    iv = [0] + [inv(i) for i in range(1, 103)]
    pos = 1
    out = []
    for _ in range(data[0] if data else 0):
        N, d, Q = data[pos:pos + 3]
        Ls = data[pos + 3:pos + 3 + Q]
        pos += 3 + Q
        if not Q:
            continue
        r = int(N ** 0.5)
        while r * r > N:
            r -= 1
        while (r + 1) * (r + 1) <= N:
            r += 1
        small = [0] * (r + 1)
        big = [0] * (N // r + 2)
        vals = []
        l = 1
        while l <= N:
            v = N // l
            vals.append(v)
            l = N // v + 1
        vals.reverse()
        for v in vals:
            s = pow(v, d, M)
            l = 2
            while l <= v:
                q = v // l
                e = v // q
                h = small[q] if q <= r else big[N // q]
                s -= (e - l + 1) * h % M
                l = e + 1
            s %= M
            if v <= r:
                small[v] = s
            else:
                big[N // v] = s
        cache = {}
        for L in Ls:
            if L not in cache:
                co = [S2[L][j] * iv[j + 1] % M for j in range(L + 1)]
                pre = [0] * (r + 1)
                for i in range(1, r + 1):
                    pre[i] = (pre[i - 1] + pow(i, L, M)) % M
                prev = 0
                tot = 0
                for x in vals:
                    if x <= r:
                        cur = pre[x]
                    else:
                        # nested evaluation of the falling factorial sum
                        cur = 0
                        for j in range(L, -1, -1):
                            cur = (cur + co[j]) * (x + 1 - j) % M
                        if L == 0:
                            cur = x % M
                    q = N // x
                    h = small[q] if q <= r else big[N // q]
                    tot += (cur - prev) * h % M
                    prev = cur
                cache[L] = tot % M
            out.append(cache[L])
    print("\n".join(map(str, out)))
main()
