// HackerRank: Chandrima and XOR
// https://www.hackerrank.com/challenges/chandrima-and-xor/problem

#include <bits/stdc++.h>
using namespace std;
int main(){int n;scanf("%d",&n);vector<long long>f={1,2};while(f.back()<=1000000000000000000LL)f.push_back(f[f.size()-1]+f[f.size()-2]);
vector<int>c(f.size(),0);while(n--){long long a;scanf("%lld",&a);while(a>0){int i=upper_bound(f.begin(),f.end(),a)-f.begin()-1;c[i]^=1;a-=f[i];}}
long long M=1000000007,p=1,r=0;for(size_t i=0;i<f.size();i++){if(c[i])r=(r+p)%M;p=p*2%M;}printf("%lld\n",r);}
