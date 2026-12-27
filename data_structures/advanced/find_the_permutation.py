# HackerRank: Find the permutation

import sys
def solve_odd(m,k,cache):
    n=2*m+1;c=m+1
    order=[]
    for j in range(m,0,-1):
        order.append(m+1+j)
        order.append(j+1)
    order=[v for v in order if v!=c]
    order.append(1)
    TR={}
    def trans(kind,o):
        key=(kind,o)
        r=TR.get(key)
        if r is not None:return r
        r=[]
        def add(rem,new,dx,cf):
            l=list(o)
            for t in rem:l.remove(t)
            if new is not None:
                if new==0:dx+=1
                else:l.append(new)
            l.sort();e=sum(q%3==1 for q in l)
            if e<2 and not(4 in l and len(l)>1):
                r.append((dx,cf,tuple(l),len(l),4 in l))
        def join(t1,t2):return 3*(t1//3)+t2%3
        heads=[t for t in o if t//3==0]
        tails=[t for t in o if t%3==0]
        _,st,en=kind
        if kind[0]=='b':
            h=3 if st else 0
            if en!=2:add([],h,0,0)
            if en:add([],h+1,0,0)
        else:
            if st:
                if en!=2:
                    add([],3,-1,1)
                    for t in heads:add([t],3+t%3,0,0)
            else:
                if en!=2:
                    add([],0,-2,2)
                    for t in tails:add([t],3*(t//3),-1,1)
                    for t in heads:add([t],t%3,-1,1)
                    for t in tails:
                        for u in heads:
                            if t!=u:add([t,u],join(t,u),0,0)
                if en:
                    add([],1,-1,1)
                    for t in tails:add([t],3*(t//3)+1,0,0)
        TR[key]=r
        return r
    FIN=((4,),(3,7),(1,5))
    def dp(U,s,t,init):
        rem=sum(U[2:m+1])+U[1]
        cur={(0,q):1 for q in init} if init else {(0,()):1}
        free=t==0
        for v in order:
            if not U[v]:continue
            isa=v<=m
            if isa:rem-=1
            lim=rem+2
            kind=('a' if isa else 'b',v==s,2 if v==t else (1 if free else 0))
            nx={}
            for (x,o),w in cur.items():
                for dx,cf,no,ln,fin in TR.get((kind,o)) or trans(kind,o):
                    x2=x+dx
                    if x2<0 or x2+ln>lim or (fin and x2):continue
                    y=w if cf==0 else (w*x if cf==1 else w*x*(x-1))
                    if not y:continue
                    z=(x2,no);nx[z]=nx.get(z,0)+y
            cur=nx
            if not cur:return 0
        return sum(w for (x,o),w in cur.items() if x==0 and o in FIN)
    bm=n
    def count(U,s):
        if sum(U)==1:return 1
        if s==c:
            U[c]=0
            r=(count(U,1) if U[1] else 0)+(count(U,bm) if U[bm] else 0)
            U[c]=1
            return r
        if not U[c]:return dp(U,s,0,())
        r=0
        if s==1 or s==bm:
            U[s]=0;r=count(U,c);U[s]=1
            o=n+1-s
            if U[o]:
                U[c]=0;r+=dp(U,s,o,());U[c]=1
            return r
        U[c]=0
        if U[1]:r+=dp(U,s,1,())
        if U[bm]:r+=dp(U,s,bm,())
        if U[1] and U[bm]:
            U[1]=U[bm]=0
            r+=dp(U,s,0,((6,),(2,),(7,),(1,)))
            U[1]=1;U[bm]=1
        U[c]=1
        return r
    def cnt(pre,U,s):
        key=(m,pre,s)
        r=cache.get(key)
        if r is None:
            r=cache[key]=count(U,s)
        return r
    U=bytearray([1])*(n+1);U[0]=0
    res=[];pre=0;prev=0
    while len(res)<n:
        if prev==0:cand=range(1,n+1)
        else:cand=[v for v in range(1,n+1) if U[v] and abs(v-prev)>=m]
        done=False
        for v in cand:
            if prev==0 and m>=5 and v<m:w=v+1 if v<3 else (v+4)<<(v-3)
            else:w=cnt(pre,U,v)
            if k<=w:
                done=True;break
            k-=w
        if not done:return None
        res.append(v);prev=v
        pre|=1<<v
        U[v]=0
    return res
def expand(p,m,M):
    D=M-m;t=m-3
    f=lambda v:v if v<=t else (v+D if v<=m+1 else (v+D if v-m-1<=t else v+2*D))
    i=p.index(m+1+t)
    B=lambda j:M+1+j
    mid=[]
    if i+1<len(p) and p[i+1]==t+1:
        for j in range(t+1,t+1+D):mid.append(j);mid.append(B(j))
        return [f(v) for v in p[:i+1]]+mid+[f(v) for v in p[i+1:]]
    for j in range(t+D,t,-1):mid.append(B(j));mid.append(j)
    return [f(v) for v in p[:i]]+mid+[f(v) for v in p[i:]]
def solve(n,k,cache):
    if n==1:return [1] if k==1 else None
    if n==3:
        l=[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
        return l[k-1] if k<=6 else None
    m=n//2
    if n%2==0:
        if k>2:return None
        r=[]
        if k==1:
            for i in range(m,0,-1):r.append(i);r.append(i+m)
        else:
            for i in range(m+1,n+1):r.append(i);r.append(i-m)
        return r
    if m<200 and k>(m+5)<<(m-1):return None
    f=1;q=k
    while True:
        w=f+1 if f<3 else (f+4)<<(f-3)
        if q<=w:break
        q-=w;f+=1
    lm=max(f+5,12)
    if m<=lm:return solve_odd(m,k,cache)
    return expand(solve_odd(lm,k,cache),lm,m)
def main():
    D=list(map(int,sys.stdin.read().split()))
    cache={};out=[]
    for i in range(1,2*D[0]+1,2):
        r=solve(D[i],D[i+1],cache)
        out.append('-1' if r is None else ' '.join(map(str,r)))
    print('\n'.join(out))
main()
