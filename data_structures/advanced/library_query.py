# HackerRank: Library Query

import sys
from array import array
def main():
    D=list(map(int,sys.stdin.buffer.read().split()));p=1;out=[]
    for _ in range(D[0]):
        n=D[p];a=D[p+1:p+1+n];p+=1+n
        C=array('H',bytes(2*1024*(n+1)))
        def add(i,v,d):
            path=[];v+=1024
            while v>1:
                if not v&1:path.append(v>>1)
                v>>=1
            while i<=n:
                b=i<<10
                for t in path:C[b+t]+=d
                i+=i&-i
        for i in range(n):add(i+1,a[i],1)
        q=D[p];p+=1
        for _ in range(q):
            if D[p]:
                x=D[p+1];k=D[p+2];p+=3
                add(x,a[x-1],-1);a[x-1]=k;add(x,k,1)
            else:
                l=D[p+1]-1;r=D[p+2];k=D[p+3];p+=4
                P=[];Q=[]
                while r>l:P.append(r<<10);r&=r-1
                while l>r:Q.append(l<<10);l&=l-1
                v=1
                while v<1024:
                    c=0
                    for b in P:c+=C[b+v]
                    for b in Q:c-=C[b+v]
                    if k<=c:v+=v
                    else:k-=c;v+=v+1
                out.append(v-1024)
    print('\n'.join(map(str,out)))
main()
