// HackerRank: Good Point
// https://www.hackerrank.com/challenges/good-point/problem

#include <bits/stdc++.h>
using namespace std;
typedef long double D;
struct Ln{ D x,y,k; };
struct El{ D cx,cy,s,k,e; };
int main(){
    int n; scanf("%d",&n);
    D xlo=-1e6L,xhi=1e6L;
    vector<Ln> lo,hi; vector<El> E; vector<pair<D,D>> V;
    for(int t=0;t<n;t++){
        int k; scanf("%d",&k);
        vector<long long> x(k),y(k);
        for(int i=0;i<k;i++) scanf("%lld %lld",&x[i],&y[i]);
        xlo=max(xlo,(D)*min_element(x.begin(),x.end()));
        xhi=min(xhi,(D)*max_element(x.begin(),x.end()));
        for(int i=0;i<k;i++){
            int j=(i+1)%k;
            if(x[i]==x[j]) continue;
            Ln l={(D)x[i],(D)y[i],(D)(y[j]-y[i])/(D)(x[j]-x[i])};
            if(x[j]>x[i]) lo.push_back(l); else hi.push_back(l);
        }
    }
    int m; scanf("%d",&m);
    for(int t=0;t<m;t++){
        long long x1,y1,x2,y2,a; scanf("%lld %lld %lld %lld %lld",&x1,&y1,&x2,&y2,&a);
        long long dx=x2-x1,dy=y2-y1,A=2*a;
        long long e=A*A-dy*dy,b2=max(0LL,A*A-dx*dx-dy*dy);
        if(e<0) e=0;
        D w=sqrtl((D)e)/2,cx=(D)(x1+x2)/2,cy=(D)(y1+y2)/2;
        xlo=max(xlo,cx-w); xhi=min(xhi,cx+w);
        if(e==0) V.push_back({cy-a,cy+a});
        else E.push_back({cx,cy,(D)(dx*dy)/(D)e,(D)A*sqrtl((D)b2)/(D)e,(D)e/4});
    }
    D a=xlo,b=xhi;
    if(a>b) a=b=(a+b)/2;
    D x=0,L=0,H=0,sl=0,sh=0;
    for(int it=0;it<200;it++){
        x=(a+b)/2;
        L=-1e9L; H=1e9L; sl=sh=0;
        for(auto&l:lo){ D y=l.y+(x-l.x)*l.k; if(y>L){ L=y; sl=l.k; } }
        for(auto&l:hi){ D y=l.y+(x-l.x)*l.k; if(y<H){ H=y; sh=l.k; } }
        for(auto&v:V){ if(v.first>L){ L=v.first; sl=0; } if(v.second<H){ H=v.second; sh=0; } }
        for(auto&q:E){
            D X=x-q.cx,r=sqrtl(max((D)0,q.e-X*X)),mid=q.cy+q.s*X;
            D g=q.k>0?q.k*X/max(r,(D)1e-15L):0;
            D y=mid-q.k*r; if(y>L){ L=y; sl=q.s+g; }
            y=mid+q.k*r; if(y<H){ H=y; sh=q.s-g; }
        }
        if(L<=H) break;
        D s=sl-sh;
        if(s>0) b=x; else if(s<0) a=x; else break;
    }
    printf("%.12Lf\n%.12Lf\n",x,(L+H)/2);
}
