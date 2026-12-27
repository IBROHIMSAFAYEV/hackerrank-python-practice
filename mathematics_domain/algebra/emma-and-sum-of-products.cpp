// HackerRank: Emma and sum of products
// https://www.hackerrank.com/challenges/emma-and-sum-of-products/problem

#include <bits/stdc++.h>
using namespace std;
int main(){
    const unsigned M=100003; int n; scanf("%d",&n);
    vector<unsigned> d(n+2,0); d[0]=1;
    for(int i=1;i<=n;i++){
        unsigned long long x; scanf("%llu",&x); unsigned a=x%M;
        // a,d < 2^17: split to stay vectorisable in 32 bits is unnecessary with 64-bit product
        unsigned *p=d.data();
        for(int j=i;j>=1;j--) p[j]=(p[j]+(unsigned long long)a*p[j-1])%M;
    }
    int q; scanf("%d",&q);
    while(q--){ int k; scanf("%d",&k); printf("%u\n",k<=n?d[k]:0); }
}
