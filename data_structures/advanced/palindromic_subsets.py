# HackerRank: Palindromic Subsets

def OUT(s):
    print(s)
import sys
def main():
    d = sys.stdin.buffer.read().split()
    n = int(d[0]); q = int(d[1])
    F = (1 << 26) - 1
    MOD = 10**9 + 7
    N = 1
    while N < n + 2:
        N *= 2
    V = [0] * (2 * N)   # letter mask of a node, its own shift applied
    T = [0] * (2 * N)   # pending shift of a node (never pushed down)
    for i, c in enumerate(d[2]):
        V[N + 1 + i] = 1 << (c - 97)
    for i in range(N - 1, 0, -1):
        V[i] = V[2*i] | V[2*i+1]
    pw = [1] * (n + 1)
    for i in range(1, n + 1):
        pw[i] = pw[i-1] * 2 % MOD
    p = 3
    out = []
    for _ in range(q):
        i = int(d[p+1]); j = int(d[p+2])
        l = N + i; r = N + j + 2
        if d[p] == b'1':
            t = int(d[p+3]) % 26
            p += 4
            if t == 0:
                continue
            u = 26 - t
            while l ^ r ^ 1:
                if not l & 1:
                    k = l + 1
                    m = V[k]
                    V[k] = (m << t | m >> u) & F
                    T[k] = (T[k] + t) % 26
                if r & 1:
                    k = r - 1
                    m = V[k]
                    V[k] = (m << t | m >> u) & F
                    T[k] = (T[k] + t) % 26
                l >>= 1; r >>= 1
                m = V[2*l] | V[2*l+1]; s = T[l]
                V[l] = (m << s | m >> (26 - s)) & F
                m = V[2*r] | V[2*r+1]; s = T[r]
                V[r] = (m << s | m >> (26 - s)) & F
            l >>= 1
            while l:
                m = V[2*l] | V[2*l+1]; s = T[l]
                V[l] = (m << s | m >> (26 - s)) & F
                l >>= 1
        else:
            p += 3
            a = b = 0
            while l ^ r ^ 1:
                if not l & 1:
                    a |= V[l + 1]
                if r & 1:
                    b |= V[r - 1]
                l >>= 1; r >>= 1
                s = T[l]
                if s:
                    a = (a << s | a >> (26 - s)) & F
                s = T[r]
                if s:
                    b = (b << s | b >> (26 - s)) & F
            k = bin(a | b).count('1')
            out.append((pw[j+1-i-k] * (k + 1) - 1) % MOD)
    OUT(chr(10).join(map(str, out)))
main()
