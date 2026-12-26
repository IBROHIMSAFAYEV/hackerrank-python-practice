# HackerRank: Fibonacci Numbers Tree

def OUT(s):
    print(s)
import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]); m = int(data[1])
    M = 10**9 + 7
    par = [0, 0] + list(map(int, data[2:n+1]))
    ch = [[] for _ in range(n + 1)]
    for v in range(2, n + 1):
        ch[par[v]].append(v)
    order = []
    st = [1]
    dep = [0] * (n + 1)
    while st:
        v = st.pop()
        order.append(v)
        dep[v] = dep[par[v]] + 1
        st.extend(ch[v])
    sz = [1] * (n + 1)
    for v in reversed(order):
        sz[par[v]] += sz[v]
    head = [0] * (n + 1)
    tin = [0] * (n + 1)
    for i, v in enumerate(order):
        tin[v] = i + 1
        if not head[v]:
            head[v] = v
        if ch[v]:
            b = max(ch[v], key=sz.__getitem__)
            head[b] = head[v]
    F = [0, 1]
    for i in range(n + 2):
        F.append((F[-1] + F[-2]) % M)
    def fib(k):   # F(k), F(k+1) by doubling
        a, b = 0, 1
        for c in bin(k)[2:]:
            a, b = a * (2 * b - a) % M, (a * a + b * b) % M
            if c == '1':
                a, b = b, (a + b) % M
        return a, b
    A = [0] * (n + 2); B = [0] * (n + 2); C = [0] * (n + 2)
    # root-path sum gains F(c+dep)-F(k+1) = F(c)F(dep-1)+F(c+1)F(dep)-F(k+1), c=k-dep[x]+2
    def value(v):
        i = tin[v]
        a = b = c = 0
        while i:
            a += A[i]; b += B[i]; c += C[i]
            i &= i - 1
        d = dep[v]
        return a * F[d-1] + b * F[d] - c
    p = n + 1
    out = []
    for _ in range(m):
        x = int(data[p+1]); y = int(data[p+2])
        if data[p] == b'U':
            c = y - dep[x] + 2
            if c >= 0:
                a, b = fib(c)
            else:
                b, a = fib(-c - 1)   # F(-t) = (-1)^(t+1) F(t)
                if c & 1:
                    b = -b
                else:
                    a = -a
            k = fib(y + 1)[0]
            i = tin[x]; j = i + sz[x]
            while i <= n:
                A[i] += a; B[i] += b; C[i] += k
                i += i & -i
            while j <= n:
                A[j] -= a; B[j] -= b; C[j] -= k
                j += j & -j
        else:
            u = x; v = y
            while head[u] != head[v]:
                if dep[head[u]] < dep[head[v]]:
                    u, v = v, u
                u = par[head[u]]
            l = u if dep[u] < dep[v] else v
            r = value(x) + value(y) - value(l)
            if par[l]:
                r -= value(par[l])
            out.append(r % M)
        p += 3
    OUT(chr(10).join(map(str, out)))
main()
