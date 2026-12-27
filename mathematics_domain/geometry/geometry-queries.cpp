// HackerRank: Geometry Queries
// https://www.hackerrank.com/challenges/geometry-queries/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,q;
ll M[100005],C[100005];
vector<int> T[1<<18];
void build(int o,int l,int r){
    vector<int>&h=T[o];
    vector<int> v;
    if(l==r){ h.push_back(l); return; }
    int m=(l+r)/2;
    build(2*o,l,m); build(2*o+1,m+1,r);
    v.resize(T[2*o].size()+T[2*o+1].size());
    merge(T[2*o].begin(),T[2*o].end(),T[2*o+1].begin(),T[2*o+1].end(),v.begin(),
        [](int a,int b){ return M[a]!=M[b]?M[a]<M[b]:C[a]<C[b]; });
    for(int i:v){
        while(!h.empty()){
            int j=h.back();
            if(M[j]==M[i]){ h.pop_back(); continue; }
            if(h.size()>1){
                int k=h[h.size()-2];
                if((__int128)(C[k]-C[i])*(M[j]-M[k]) <= (__int128)(C[k]-C[j])*(M[i]-M[k])){ h.pop_back(); continue; }
            }
            break;
        }
        h.push_back(i);
    }
}
bool ask(int o,int l,int r,int a,int b,ll x,ll y){
    if(a>r||b<l) return false;
    if(a<=l&&r<=b){
        vector<int>&h=T[o];
        int lo=0,hi=h.size()-1;
        while(lo<hi){
            int m=(lo+hi)/2;
            if(M[h[m+1]]*x+C[h[m+1]] > M[h[m]]*x+C[h[m]]) lo=m+1; else hi=m;
        }
        return M[h[lo]]*x+C[h[lo]]>y;
    }
    int m=(l+r)/2;
    return ask(2*o,l,m,a,b,x,y)||ask(2*o+1,m+1,r,a,b,x,y);
}
int main(){
    scanf("%d",&n);
    for(int i=1;i<=n;i++) scanf("%lld %lld",&M[i],&C[i]);
    build(1,1,n);
    scanf("%d",&q);
    while(q--){
        int l,r; ll x,y; scanf("%d %d %lld %lld",&l,&r,&x,&y);
        puts(ask(1,1,n,l,r,x,y)?"YES":"NO");
    }
}
