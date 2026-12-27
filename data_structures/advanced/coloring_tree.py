# HackerRank: Coloring Tree

import sys
def main():
    D=sys.stdin.buffer.read().split()
    n=int(D[0]);m=int(D[1]);root=int(D[2])
    E=list(map(int,D[3:3+2*(n-1)]));p=3+2*(n-1)
    adj=[[] for _ in range(n+1)]
    for i in range(0,len(E),2):
        adj[E[i]].append(E[i+1]);adj[E[i+1]].append(E[i])
    S=[None]*(n+1)
    for i in range(1,n+1):S[i]={D[p+i-1]}
    p+=n
    par=[0]*(n+1);order=[root]
    for u in order:
        for w in adj[u]:
            if w!=par[u]:par[w]=u;order.append(w)
    A=[0]*(n+1)
    for u in reversed(order):
        s=S[u];A[u]=len(s);q=par[u]
        if q:
            t=S[q]
            if len(t)<len(s):s,t=t,s
            t|=s;S[q]=t;S[u]=None
    print('\n'.join([str(A[int(x)]) for x in D[p:p+m]]))
main()
