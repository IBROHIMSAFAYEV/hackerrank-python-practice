# HackerRank: White Falcon And Tree

import sys
from bisect import bisect_right
def main():
    D=list(map(int,sys.stdin.buffer.read().split()))
    P=10**9+7
    n=D[0];FA=[0]+D[1:2*n+1:2];FB=[0]+D[2:2*n+2:2];p=2*n+1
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
    top=[0]*(n+1);pos=[0]*(n+1);H=[None]*(n+1)
    for u in order:
        if u==1 or heavy[par[u]]!=u:
            w=u;L=[]
            while w:
                top[w]=u;pos[w]=len(L);L.append(w);w=heavy[w]
            m=len(L);N=1
            while N<m:N*=2
            A=[1]*(2*N);X=[0]*(2*N)
            A[N:N+m]=[FA[w] for w in L];X[N:N+m]=[FB[w] for w in L];Y=X[:]
            for i in range(N-1,0,-1):
                l=2*i;r=l+1;a=A[l];b=A[r]
                A[i]=a*b%P;X[i]=(b*X[l]+X[r])%P;Y[i]=(a*Y[r]+Y[l])%P
            H[u]=(list(range(m)),m,[FA[w] for w in L],[FB[w] for w in L],N,A,X,Y)
    def pwf(a,b,k):
        if k==1:return a,b
        if a==1:return 1,b*k%P
        if a==0:return 0,b
        t=pow(a,k,P)
        return t,(t-1)*pow(a-1,P-2,P)%P*b%P
    def put(N,A,X,Y,i,a,b):
        i+=N;A[i]=a;X[i]=Y[i]=b;i>>=1
        while i:
            l=2*i;r=l+1;a=A[l];b=A[r]
            A[i]=a*b%P;X[i]=(b*X[l]+X[r])%P;Y[i]=(a*Y[r]+Y[l])%P
            i>>=1
    def assign(t,l,r,a,b):
        S,m,F,G,N,A,X,Y=H[t]
        i=bisect_right(S,l)-1;j=bisect_right(S,r)-1
        s=S[i];e=S[j+1] if j+1<len(S) else m
        g=S[j];f0=F[g];g0=G[g]
        new=[l]
        if e>r+1:
            new.append(r+1);F[r+1]=f0;G[r+1]=g0
            x,y=pwf(f0,g0,e-r-1);put(N,A,X,Y,r+1,x,y)
        if s<l:
            x,y=pwf(F[s],G[s],l-s);put(N,A,X,Y,s,x,y)
            i+=1
        for k in S[i:j+1]:
            if k!=l:put(N,A,X,Y,k,1,0)
        S[i:j+1]=new
        F[l]=a;G[l]=b
        x,y=pwf(a,b,r-l+1);put(N,A,X,Y,l,x,y)
    def ask(t,l,r,x,up):
        S,m,F,G,N,A,X,Y=H[t]
        i=bisect_right(S,l)-1;j=bisect_right(S,r)-1
        if i==j:
            a,b=pwf(F[S[i]],G[S[i]],r-l+1);return (a*x+b)%P
        c,d=pwf(F[S[i]],G[S[i]],S[i+1]-l)
        g=S[j];e,f=pwf(F[g],G[g],r-g+1)
        lo=S[i+1]+N;hi=g+N;LL=[];RR=[]
        while lo<hi:
            if lo&1:LL.append(lo);lo+=1
            if hi&1:hi-=1;RR.append(hi)
            lo>>=1;hi>>=1
        if up:
            x=(e*x+f)%P
            for k in RR:x=(A[k]*x+Y[k])%P
            LL.reverse()
            for k in LL:x=(A[k]*x+Y[k])%P
            return (c*x+d)%P
        x=(c*x+d)%P
        for k in LL:x=(A[k]*x+X[k])%P
        RR.reverse()
        for k in RR:x=(A[k]*x+X[k])%P
        return (e*x+f)%P
    q=D[p];p+=1;out=[]
    for _ in range(q):
        u=D[p+1];v=D[p+2];x=D[p+3]
        if D[p]==1:
            y=D[p+4];p+=5
            while top[u]!=top[v]:
                if dep[top[u]]<dep[top[v]]:u,v=v,u
                t=top[u];assign(t,0,pos[u],x,y);u=par[t]
            a=pos[u];b=pos[v]
            if a>b:a,b=b,a
            assign(top[u],a,b,x,y)
        else:
            p+=4;W=[]
            while top[u]!=top[v]:
                if dep[top[u]]>=dep[top[v]]:
                    t=top[u];x=ask(t,0,pos[u],x,1);u=par[t]
                else:
                    t=top[v];W.append((t,pos[v]));v=par[t]
            a=pos[u];b=pos[v]
            x=ask(top[u],b,a,x,1) if a>=b else ask(top[u],a,b,x,0)
            while W:
                t,b=W.pop();x=ask(t,0,b,x,0)
            out.append(x)
    print('\n'.join(map(str,out)))
main()
