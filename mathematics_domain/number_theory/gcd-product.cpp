// HackerRank: GCD Product
// https://www.hackerrank.com/challenges/gcd-product/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;const ll M=1000000007;
int main(){ll n,m;cin>>n>>m;if(n>m)swap(n,m);vector<bool>c(n+1);ll r=1;
for(ll p=2;p<=n;p++)if(!c[p]){for(ll j=p*p;j<=n;j+=p)c[j]=1;ll e=0;for(ll q=p;q<=n;q*=p)e+=(n/q)*(m/q);
ll b=p;while(e){if(e&1)r=r*b%M;b=b*b%M;e>>=1;}}
cout<<r<<endl;}
