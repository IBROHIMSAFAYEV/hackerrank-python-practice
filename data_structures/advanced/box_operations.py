# HackerRank: Box Operations

def OUT(s):
    print(s)
import sys
def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q = data[0], data[1]
    N = 1
    while N < n + 2:
        N *= 2
    INF = 1 << 60
    # values of a node already include its own tag T; tags are never pushed down
    lo = [INF] * (2 * N); hi = [-INF] * (2 * N); S = [0] * (2 * N); T = [0] * (2 * N)
    for i in range(n):
        lo[N+1+i] = hi[N+1+i] = S[N+1+i] = data[2+i]
    for i in range(N - 1, 0, -1):
        a = 2 * i; b = a + 1
        lo[i] = min(lo[a], lo[b]); hi[i] = max(hi[a], hi[b]); S[i] = S[a] + S[b]
    W = [0] * (2 * N)
    for i in range(N, 2 * N):
        W[i] = 1
    for i in range(N - 1, 0, -1):
        W[i] = 2 * W[2*i]
    def pull(i):
        a = 2 * i; b = a + 1; t = T[i]
        x = lo[a]; y = lo[b]
        lo[i] = (x if x < y else y) + t
        x = hi[a]; y = hi[b]
        hi[i] = (x if x > y else y) + t
        S[i] = S[a] + S[b] + t * W[i]
    def div(root, off, d):
        # whole subtree: once max and min drop by the same amount the division is an addition
        st = [(root, off)]
        while st:
            i, off = st.pop()
            if i < 0:
                pull(~i)
                continue
            a = hi[i] + off; b = lo[i] + off
            x = a // d - a
            if x == b // d - b:
                hi[i] += x; lo[i] += x; S[i] += x * W[i]; T[i] += x
            else:
                st.append((~i, 0))
                off += T[i]
                st.append((2 * i, off)); st.append((2 * i + 1, off))
    out = []
    p = 2 + n
    for _ in range(q):
        t = data[p]
        l = data[p+1] + N; r = data[p+2] + N + 2
        if t < 3:
            c = data[p+3]
            p += 4
            if t == 1:
                while l ^ r ^ 1:
                    if not l & 1:
                        i = l + 1
                        lo[i] += c; hi[i] += c; T[i] += c; S[i] += c * W[i]
                    if r & 1:
                        i = r - 1
                        lo[i] += c; hi[i] += c; T[i] += c; S[i] += c * W[i]
                    l >>= 1; r >>= 1
                    pull(l); pull(r)
                l >>= 1
                while l:
                    pull(l)
                    l >>= 1
            else:
                nodes = []
                a = l; b = r
                while a ^ b ^ 1:
                    if not a & 1:
                        nodes.append(a + 1)
                    if b & 1:
                        nodes.append(b - 1)
                    a >>= 1; b >>= 1
                for i in nodes:
                    off = 0
                    j = i >> 1
                    while j:
                        off += T[j]
                        j >>= 1
                    div(i, off, c)
                while l ^ r ^ 1:
                    l >>= 1; r >>= 1
                    pull(l); pull(r)
                l >>= 1
                while l:
                    pull(l)
                    l >>= 1
        elif t == 3:
            p += 3
            a = b = INF
            while l ^ r ^ 1:
                if not l & 1 and lo[l+1] < a:
                    a = lo[l+1]
                if r & 1 and lo[r-1] < b:
                    b = lo[r-1]
                l >>= 1; r >>= 1
                a += T[l]; b += T[r]
            if b < a:
                a = b
            l >>= 1
            while l:
                a += T[l]
                l >>= 1
            out.append(a)
        else:
            p += 3
            s = x = y = 0
            while l ^ r ^ 1:
                if not l & 1:
                    s += S[l+1]; x += W[l]
                if r & 1:
                    s += S[r-1]; y += W[r]
                l >>= 1; r >>= 1
                s += T[l] * x + T[r] * y
            x += y
            l >>= 1
            while l:
                s += T[l] * x
                l >>= 1
            out.append(s)
    OUT(chr(10).join(map(str, out)))
main()
