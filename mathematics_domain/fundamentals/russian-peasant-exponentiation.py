# HackerRank: Russian Peasant Exponentiation
# https://www.hackerrank.com/challenges/russian-peasant-exponentiation/problem

import sys
def main():
    D=list(map(int,sys.stdin.buffer.read().split()))
    out=[]
    for i in range(1,4*D[0]+1,4):
        a,b,k,m=D[i:i+4]
        x=1%m;y=0
        a%=m;b%=m
        while k:
            if k&1:
                x,y=(x*a-y*b)%m,(x*b+y*a)%m
            k>>=1
            if k:
                a,b=(a-b)*(a+b)%m,2*a*b%m
        out.append("%d %d"%(x,y))
    print("\n".join(out))
main()
