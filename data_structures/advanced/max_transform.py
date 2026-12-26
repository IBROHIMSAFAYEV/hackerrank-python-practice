# HackerRank: Max Transform

import sys
def main():
    D = list(map(int, sys.stdin.buffer.read().split()))
    n = D[0]
    A = D[1:n+1]
    MOD = 10**9+7
    M = max(A)
    N = n*(n+1)//2
    total = N*(N+1)//2
    used = 0
    ans = 0
    for m in range(1, n+1):
        used += m*(m+1)//2
    left = [0]*n
    right = [0]*n
    st = []
    for i in range(n):
        while st and A[st[-1]] <= A[i]:
            right[st.pop()] = i
        left[i] = st[-1] if st else -1
        st.append(i)
    for i in st:
        right[i] = n
    for i in range(n):
        a = i-left[i]
        b = right[i]-i
        ans += A[i]*(a*b*(a+b)//2)
    p = A.index(M)
    P = []
    c = 0
    for e in range(p):
        c = max(c, A[e])
        P.append(c)
    G = []
    c = 0
    for s in range(1, n-p):
        c = max(c, A[n-s])
        G.append(c)
    def S(x, t):
        if t <= x:
            return t*(t+1)//2
        return x*(x+1)//2+(t-x)*x
    j = 0
    lg = len(G)
    for e in range(p):
        while j < lg and G[j] <= P[e]:
            j += 1
        w = S(e, j)
        ans += P[e]*w
        used += w
    j = 0
    for s in range(1, lg+1):
        while j < p and P[j] < G[s-1]:
            j += 1
        if j > 1:
            w = S(s, j-1)
            ans += G[s-1]*w
            used += w
    ans += M*(total-used)
    print(ans % MOD)
main()
