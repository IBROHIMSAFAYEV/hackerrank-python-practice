// HackerRank: Painting Figures
// https://www.hackerrank.com/challenges/painting-figures/problem

#include <bits/stdc++.h>
using namespace std;
typedef long double D;
typedef complex<long double> P;
const D PI=acosl(-1.0L);
D dot(P a,P b){ return (conj(a)*b).real(); }
D crs(P a,P b){ return (conj(a)*b).imag(); }
int n;
vector<P> A,B,U,N; vector<D> r,L;
// is the point p with outward normal q of figure i hidden by figure j
bool hid(int i,int j,P p,P q){
    P v=p-A[j]; D s=min(max(dot(v,U[j]),(D)0),L[j]);
    P w=v-s*U[j]; D d=abs(w);
    if(fabs(d-r[j])<1e-11L*(1+r[j])) return dot(w,q)>0&&j<i;
    return d<r[j];
}
template<class F,class G> vector<pair<D,D>> freeParts(D len,F brk,G at,int i){
    vector<pair<D,D>> c;
    for(int j=0;j<n;j++) if(j!=i){
        vector<D> t; brk(j,t);
        vector<D> z={0,len};
        for(D x:t) if(x==x) z.push_back(min(max(x,(D)0),len));
        sort(z.begin(),z.end());
        for(size_t k=0;k+1<z.size();k++) if(z[k+1]>z[k]){
            auto w=at((z[k]+z[k+1])/2);
            if(hid(i,j,w.first,w.second)) c.push_back({z[k],z[k+1]});
        }
    }
    sort(c.begin(),c.end());
    vector<pair<D,D>> o; D e=0;
    for(auto&x:c){ if(x.first>e) o.push_back({e,x.first}); e=max(e,x.second); }
    if(e<len) o.push_back({e,len});
    return o;
}
int main(){
    int m; scanf("%d",&m);
    set<array<int,5>> S;
    for(int i=0;i<m;i++){ array<int,5> a; for(int&v:a) scanf("%d",&v); S.insert(a); }
    for(auto&a:S){
        P p(a[0],a[1]),q(a[2],a[3]);
        A.push_back(p); B.push_back(q); r.push_back(a[4]); L.push_back(abs(q-p));
        U.push_back((q-p)/abs(q-p)); N.push_back(U.back()*P(0,-1));
    }
    n=A.size();
    D area=0;
    for(int i=0;i<n;i++) for(int sd=1;sd>=-1;sd-=2){
        P nn=N[i]*(D)sd,u=U[i]*(D)sd,p0=(sd==1?A[i]:B[i])+nn*r[i];
        auto o=freeParts(L[i],[&](int j,vector<D>&t){
            D c=crs(u,U[j]);
            for(int e=0;e<2;e++){
                if(fabs(c)>1e-14) t.push_back(crs(A[j]+N[j]*(e?-r[j]:r[j])-p0,U[j])/c);
                P w=(e?A[j]:B[j])-p0; D s=dot(w,u),x=crs(u,w),h=r[j]*r[j]-x*x;
                if(h>=-1e-9L){ h=sqrt(max(h,(D)0)); t.push_back(s-h); t.push_back(s+h); }
            }
        },[&](D x){ return make_pair(p0+u*x,nn); },i);
        for(auto&x:o) area+=(x.second-x.first)*crs(p0,u)/2;
        P C=sd==1?B[i]:A[i]; D t0=arg(nn),R=r[i];
        o=freeParts(PI,[&](int j,vector<D>&t){
            auto put=[&](D v){ v=fmod(v-t0,2*PI); if(v<0) v+=2*PI; t.push_back(v); };
            for(int e=0;e<2;e++){
                D d=dot(A[j]+N[j]*(e?-r[j]:r[j])-C,N[j])/R;
                if(fabs(d)<=1+1e-11L){ D g=acos(min(max(d,(D)-1),(D)1)),f=arg(N[j]); put(f-g); put(f+g); }
                P w=(e?A[j]:B[j])-C; D l=abs(w);
                if(l>0){
                    d=(l*l+R*R-r[j]*r[j])/(2*l*R);
                    if(fabs(d)<=1+1e-11L){ D g=acos(min(max(d,(D)-1),(D)1)),f=arg(w); put(f-g); put(f+g); }
                }
            }
        },[&](D x){ P q=polar((D)1,x+t0); return make_pair(C+q*R,q); },i);
        for(auto&x:o){
            D a=x.first+t0,b=x.second+t0;
            area+=(R*R*(b-a)+R*(C.real()*(sin(b)-sin(a))-C.imag()*(cos(b)-cos(a))))/2;
        }
    }
    printf("%.10Lf\n",area);
}
