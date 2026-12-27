# HackerRank: To Heap or Not to Heap
# https://www.hackerrank.com/challenges/to-heap-or-not-to-heap/problem

import sys
def main():
    M = 10**9 + 7
    d = list(map(int, sys.stdin.read().split()))
    n = d[0]
    a = d[1:n+1]
    # seg(i) = [i, next strictly greater). It splits into complete trees;
    # G_i(x) counts these splits by number of trees (kept only up to depth + 1).
    depth = [0] * n
    st = []
    for i in range(n):
        while st and st[-1] < a[i]:
            st.pop()
        depth[i] = len(st)
        st.append(a[i])
    if len(st) == 0 or max(a) != a[0]:
        print(0)
        return
    sv = []
    sp = []
    for i in range(n - 1, -1, -1):
        v = a[i]
        cap = depth[i] + 3     # max useful number of trees among children, +1
        Q = [1]
        while sv and sv[-1] <= v:
            sv.pop()
            G = sp.pop()
            if len(Q) == 1:
                q0 = Q[0]
                Q = [x * q0 for x in G] if q0 != 1 else G
            else:
                R = [0] * min(cap, len(Q) + len(G) - 1)
                lr = len(R)
                for x, c in enumerate(Q):
                    if c:
                        y = x
                        for g in G:
                            if y >= lr:
                                break
                            if g:
                                R[y] += c * g
                            y += 1
                Q = [z % M for z in R]
        # leaf: x*Q ; inner: Q/x for terms with at least 2 trees
        R = [0] + Q
        for m in range(2, len(Q)):
            R[m-1] += Q[m]
        del R[depth[i] + 2:]
        sv.append(v)
        sp.append([z % M for z in R])
    G = sp[0]
    print(G[1] % M if len(sp) == 1 and len(G) > 1 else 0)
main()
