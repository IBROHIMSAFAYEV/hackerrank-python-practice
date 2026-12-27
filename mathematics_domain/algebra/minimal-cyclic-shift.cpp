// HackerRank: Minimal Cyclic Shift
// https://www.hackerrank.com/challenges/minimal-cyclic-shift/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll; const ll P=998244353;
ll pw(ll b,ll e){ ll r=1; while(e){ if(e&1) r=r*b%P; b=b*b%P; e>>=1;} return r; }
void ntt(vector<ll>&a,bool inv){
    int n=a.size();
    for(int i=1,j=0;i<n;i++){ int b=n>>1; for(;j&b;b>>=1) j^=b; j^=b; if(i<j) swap(a[i],a[j]); }
    for(int l=2;l<=n;l<<=1){
        ll w=pw(3,(P-1)/l); if(inv) w=pw(w,P-2);
        vector<ll> W(l/2,1); for(int k=1;k<l/2;k++) W[k]=W[k-1]*w%P;
        for(int i=0;i<n;i+=l) for(int k=0;k<l/2;k++){ ll u=a[i+k],v=a[i+k+l/2]*W[k]%P; a[i+k]=u+v<P?u+v:u+v-P; a[i+k+l/2]=u>=v?u-v:u-v+P; }
    }
    if(inv){ ll z=pw(n,P-2); for(auto&x:a) x=x*z%P; }
}
vector<ll> conv(vector<ll> a,vector<ll> b){
    int n=1; while(n<(int)(a.size()+b.size())) n<<=1; a.resize(n); b.resize(n);
    ntt(a,0); ntt(b,0); for(int i=0;i<n;i++) a[i]=a[i]*b[i]%P; ntt(a,1); return a;
}
int main(){
    int n; ll k; cin>>n>>k; vector<ll> a(n),b(n); for(auto&x:a) cin>>x; for(auto&x:b) cin>>x;
    if(k>=n-1){ cout<<0; return 0; }
    int o=k+1,L=n-o; vector<ll> c(o+1,1);
    for(int i=1;i<=o;i++) c[i]=(P-c[i-1])%P*(o-i+1)%P*pw(i,P-2)%P;
    vector<ll> bb=b; bb.insert(bb.end(),b.begin(),b.end());
    vector<ll> A=conv(a,c),B=conv(bb,c); vector<ll> s(A.begin()+o,A.begin()+n);
    s.push_back(-1); s.insert(s.end(),B.begin()+o,B.begin()+o+n+L-1);
    vector<int> z(s.size(),0);
    for(int i=1;i<(int)s.size();i++){ int j=z[i-1]; while(j&&s[i]!=s[j]) j=z[j-1]; if(s[i]==s[j]) j++; z[i]=j; if(j==L){ cout<<i-2*L; return 0; } }
    cout<<-1;
}
