# HackerRank: Recalling Early Days GP with Trees

import sys
def main():
    D=list(map(int,sys.stdin.buffer.read().split()))
    P=100711433
    n=D[0];R=D[1]%P;p=2
    adj=[[] for _ in range(n+1)]
    for _ in range(n-1):
        x=D[p];y=D[p+1];p+=2
        adj[x].append(y);adj[y].append(x)
    par=[0]*(n+1);order=[1];dep=[0]*(n+1)
    for u in order:
        for w in adj[u]:
            if w!=par[u]:
                par[w]=u;dep[w]=dep[u]+1;order.append(w)
    sz=[1]*(n+1);heavy=[0]*(n+1);sz[0]=0
    for u in reversed(order):
        q=par[u]
        if q:
            sz[q]+=sz[u]
            if sz[u]>sz[heavy[q]]:heavy[q]=u
    top=[0]*(n+1)
    for u in order:
        top[u]=top[par[u]] if u!=1 and heavy[par[u]]==u else u
    def lca(a,b):
        while top[a]!=top[b]:
            if dep[top[a]]>=dep[top[b]]:a=par[top[a]]
            else:b=par[top[b]]
        return a if dep[a]<dep[b] else b
    pw=[1]*(n+2);iv=[1]*(n+2);I=pow(R,P-2,P)
    for i in range(1,n+2):
        pw[i]=pw[i-1]*R%P;iv[i]=iv[i-1]*I%P
    U=[0]*(n+1);C=[0]*(n+1)
    u=D[p];q=D[p+1];p+=2
    for _ in range(u):
        i=D[p];j=D[p+1];x=D[p+2];p+=3
        if R==0:
            U[i]+=x;continue
        l=lca(i,j);d=dep[i]-dep[l]
        U[i]+=x;U[par[l]]-=x*pw[d+1]
        c=x*pw[d]*iv[dep[l]]%P
        C[j]+=c;C[l]-=c
    V=[0]*(n+1)
    for v in reversed(order):
        a=U[v]%P;c=C[v]%P
        V[v]=a+c*pw[dep[v]]
        w=par[v];U[w]+=a*R;C[w]+=c
    T=[0]*(n+1)
    for v in order:T[v]=(T[par[v]]+V[v])%P
    out=[]
    for _ in range(q):
        i=D[p];j=D[p+1];p+=2
        l=lca(i,j)
        out.append((T[i]+T[j]-T[l]-T[par[l]])%P)
    print('\n'.join(map(str,out)))
main()
