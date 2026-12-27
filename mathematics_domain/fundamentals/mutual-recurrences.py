# HackerRank: Mutual Recurrences
# https://www.hackerrank.com/challenges/mutual-recurrences/problem

P=10**9
def mul(A,B,s=None):
    R=[0]*(len(A)+len(B)-1)
    for i,u in enumerate(A):
        if u:
            for j,v in enumerate(B):
                R[i+j]+=u*v
    return [t%P for t in R]
L=45
def solve(a,b,c,d,e,f,g,h,n):
    if n<0:
        return 1,1
    X=[];Y=[]
    for i in range(L):
        G=lambda S,j:S[j] if j>=0 else 1
        x=G(X,i-a)+G(Y,i-b)+G(Y,i-c)+i*d**i
        y=G(Y,i-e)+G(X,i-f)+G(X,i-g)+i*h**i
        X.append(x%P);Y.append(y%P)
    if n<L:
        return X[n],Y[n]
    Q=[0]*21
    Q[0]+=1;Q[a]-=1;Q[e]-=1;Q[a+e]+=1
    for i in (b,c):
        for j in (f,g):
            Q[i+j]-=1
    for w in (d,d,h,h):
        Q=mul(Q,[1,-w])
    while Q[-1]==0:
        Q.pop()
    U=mul(X,Q)[:L];V=mul(Y,Q)[:L]
    while n:
        N=[-t if i&1 else t for i,t in enumerate(Q)]
        U=mul(U,N)[n&1::2];V=mul(V,N)[n&1::2]
        Q=mul(Q,N)[::2]
        n>>=1
    return U[0]%P,V[0]%P
for _ in range(int(input())):
    print(*solve(*map(int,input().split())))
