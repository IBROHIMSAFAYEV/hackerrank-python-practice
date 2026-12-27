// HackerRank: Unfriendly Numbers
// https://www.hackerrank.com/challenges/unfriendly-numbers/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int main(){int n;ll f;scanf("%d %lld",&n,&f);vector<ll>g(n);for(auto&x:g){scanf("%lld",&x);x=__gcd(x,f);}
sort(g.begin(),g.end());g.erase(unique(g.begin(),g.end()),g.end());
int r=0;auto chk=[&](ll d){for(ll x:g)if(x%d==0)return;r++;};
for(ll i=1;i*i<=f;i++)if(f%i==0){chk(i);if(i*i!=f)chk(f/i);}
printf("%d\n",r);}
