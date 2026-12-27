# HackerRank: Starfleet

import sys
from bisect import bisect_left,bisect_right
def main():
    D=list(map(int,sys.stdin.buffer.read().split()))
    n,q=D[0],D[1]
    e=3+3*n
    pts=sorted(zip(D[4:e:3],D[5:e:3]))
    ys=[t[0] for t in pts];ids={}
    f=[ids.setdefault(t[1],len(ids)) for t in pts]
    W=n+1
    g=[[] for _ in ids]
    for i in range(n):g[f[i]].append(i)
    P=[-1]*(n+1);R=[0]*n
    for k in range(len(g)):
        for i in g[k]:
            R[i]=len(P);P.append(k*W+i)
    P+=[1<<60]*(n+1)
    E=[k*W for k in f]
    B=160;nb=n//B+1
    T=[]
    for s in range(nb):
        cnt=[0]*len(g);m=0;row=[0]*(s+1)
        for b in range(s,nb):
            for k in f[b*B:b*B+B]:
                c=cnt[k]+1;cnt[k]=c
                if c>m:m=c
            row.append(m)
        T.append(row)
    out=[]
    for j in range(e,e+3*q,3):
        hi=D[j];lo=D[j+1]
        if lo>hi:lo,hi=hi,lo
        l=bisect_left(ys,lo);r=bisect_right(ys,hi)-1
        if l>r:out.append(0);continue
        bl=(l+B-1)//B;br=(r+1)//B
        if bl<br:
            a=T[bl][br];x=bl*B;y=br*B
        else:
            a=0;x=r+1;y=r+1
        for i in range(l,x):
            z=E[i]+r;k=R[i]
            while P[k+a]<=z:a+=1
        for i in range(y,r+1):
            z=E[i]+l;k=R[i]
            while P[k-a]>=z:a+=1
        out.append(a)
    print('\n'.join(map(str,out)))
main()
