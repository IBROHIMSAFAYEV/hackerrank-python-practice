// HackerRank: The Black Box
// https://www.hackerrank.com/challenges/black-box-1/problem

#include <bits/stdc++.h>
using namespace std;
int main(){
    int n; if(scanf("%d",&n)!=1) return 0;
    vector<long long> a(n); vector<int> e(n,n);
    for(auto&x:a) scanf("%lld",&x);
    unordered_map<long long,int> nx; nx.reserve(2*n);
    for(int i=n-1;i>=0;i--){
        if(a[i]<0) nx[-a[i]]=i;
        else { auto it=nx.find(a[i]); if(it!=nx.end()){ e[i]=it->second; nx.erase(it);} }
    }
    unsigned B[32]={0}; int D[32]={0};
    string out;
    for(int i=0;i<n;i++){
        if(a[i]>0){
            unsigned x=a[i]; int t=e[i];
            for(int b=31;b>=0&&x;b--) if(x>>b&1){
                if(!B[b]){B[b]=x;D[b]=t;break;}
                if(D[b]<t){swap(B[b],x);swap(D[b],t);}
                x^=B[b];
            }
        }
        unsigned r=0;
        for(int b=31;b>=0;b--) if(B[b]&&D[b]>i&&(r^B[b])>r) r^=B[b];
        out+=to_string(r); out+='\n';
    }
    fputs(out.c_str(),stdout);
}
