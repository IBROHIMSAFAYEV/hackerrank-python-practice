// HackerRank: Permutation Equations
// https://www.hackerrank.com/challenges/permutation-equations/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll; const ll P=1000000007;
int main(){
    int T; scanf("%d",&T); vector<array<ll,4>> Q(T); vector<ll> A(T);
    for(int i=0;i<T;i++){ scanf("%lld %lld %lld",&Q[i][0],&Q[i][1],&Q[i][2]); Q[i][3]=i; }
    sort(Q.begin(),Q.end());
    const int K=61; ll r[K]={0}; r[0]=1; ll f=1; ll n=0;
    for(auto&q:Q){
        while(n<q[0]-1){ n++; f=f*n%P; for(int k=K-1;k>=0;k--) r[k]=(r[k]*(n-1)+(k?r[k-1]:0))%P; }
        ll s=0;
        if(q[1]<=q[2]){
            for(int k=0;k<K;k++) if(q[1]<=(1LL<<k)&&(1LL<<k)<=q[2]) s+=r[k];
            if(q[1]==0) s+=f*(q[0]-1)%P;
        }
        A[q[3]]=s%P;
    }
    for(ll x:A) printf("%lld\n",x);
}
