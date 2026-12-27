// HackerRank: Rational Sums
// https://www.hackerrank.com/challenges/rational-sums/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll; const ll P=1000000007;
ll pw(ll b,ll e){ ll r=1; b%=P; while(e){ if(e&1) r=r*b%P; b=b*b%P; e>>=1;} return r; }
int main(){
    int m; cin>>m; vector<ll> a(m),b(m-1); for(auto&x:a) cin>>x; for(auto&x:b) cin>>x;
    vector<ll> H(5002,0); for(int i=1;i<5002;i++) H[i]=(H[i-1]+pw(i,P-2))%P;
    ll s=0;
    for(int i=0;i<m;i++){
        ll v=0; for(int j=m-2;j>=0;j--) v=(b[j]-v*a[i])%P;
        ll q=1; for(int j=0;j<m;j++) if(j!=i) q=q*(a[j]-a[i])%P;
        v=(v+P)%P; q=(q+P)%P;
        s=(s+v*pw(q,P-2)%P*H[a[i]])%P;
    }
    cout<<(P-s)%P<<endl;
}
