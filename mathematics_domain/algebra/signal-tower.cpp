// HackerRank: Signal Tower
// https://www.hackerrank.com/challenges/signal-tower/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,q;
struct T{
    vector<ll> v; vector<vector<int>> z; vector<vector<ll>> s; int B; vector<ll> pre; vector<int> nz;
    T(const vector<ll>&a){
        v=a; sort(v.begin(),v.end()); v.erase(unique(v.begin(),v.end()),v.end());
        B=1; while((1<<B)<(int)v.size()) B++;
        vector<int> c(n); for(int i=0;i<n;i++) c[i]=lower_bound(v.begin(),v.end(),a[i])-v.begin();
        pre.assign(n+1,0); for(int i=0;i<n;i++) pre[i+1]=pre[i]+a[i];
        z.resize(B); s.resize(B); nz.resize(B);
        for(int b=B-1;b>=0;b--){
            z[b].assign(n+1,0); vector<int> x,y;
            for(int i=0;i<n;i++){ int t=c[i]>>b&1; z[b][i+1]=z[b][i]+!t; (t?y:x).push_back(c[i]); }
            nz[b]=x.size(); x.insert(x.end(),y.begin(),y.end()); c=x;
            s[b].assign(n+1,0); for(int i=0;i<n;i++) s[b][i+1]=s[b][i]+v[c[i]];
        }
    }
    ll get(int l,int r){
        int len=r-l,k=len/2; ll tot=pre[r]-pre[l],low=0; int m=0;
        for(int b=B-1;b>=0;b--){
            int l0=z[b][l],r0=z[b][r],c=r0-l0;
            if(k>=c){ k-=c; low+=s[b][r0]-s[b][l0]; m|=1<<b; l=nz[b]+l-l0; r=nz[b]+r-r0; }
            else { l=l0; r=r0; }
        }
        low+=k*v[m];
        return tot-2*low-(len&1?v[m]:0);
    }
};
int main(){
    scanf("%d %d",&n,&q); vector<ll> a(n),b(n),u(n),w(n);
    for(auto&x:a) scanf("%lld",&x); for(auto&x:b) scanf("%lld",&x);
    for(int i=0;i<n;i++){u[i]=a[i]+b[i];w[i]=a[i]-b[i];}
    T U(u),W(w);
    while(q--){ int l,r; scanf("%d %d",&l,&r); ll x=U.get(l-1,r)+W.get(l-1,r); printf("%lld.%d\n",x/2,x&1?5:0); }
}
