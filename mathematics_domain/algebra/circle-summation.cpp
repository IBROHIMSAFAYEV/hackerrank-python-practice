// HackerRank: Circle Summation
// https://www.hackerrank.com/challenges/circle-summation/problem

#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ll; typedef vector<vector<ll>> V;
const ll P=1000000007;
V mul(const V&A,const V&B){
    int n=A.size(); V C(n,vector<ll>(n,0));
    for(int i=0;i<n;i++) for(int k=0;k<n;k++) if(A[i][k]) for(int j=0;j<n;j++) C[i][j]=(C[i][j]+A[i][k]*B[k][j])%P;
    return C;
}
int main(){
    int t; cin>>t;
    while(t--){
        int n; long long m; cin>>n>>m; vector<ll> a(n); for(auto&x:a) cin>>x;
        V M(n,vector<ll>(n,0)), X(n,vector<ll>(n));
        for(int i=0;i<n;i++) M[i][i]=1;
        auto step=[&](V&A,int j){int p=(j+n-1)%n,q=(j+1)%n; for(int c=0;c<n;c++) A[j][c]=(A[j][c]+A[p][c]+A[q][c])%P;};
        for(int j=0;j<n;j++) step(M,j);
        for(int j=0;j<n;j++) for(int i=0;i<n;i++) X[j][i]=a[(i+j)%n]%P;
        long long e=m/n;
        while(e){ if(e&1) X=mul(M,X); M=mul(M,M); e>>=1; }
        for(int j=0;j<m%n;j++) step(X,j);
        for(int i=0;i<n;i++) for(int j=0;j<n;j++) cout<<X[(j-i+n)%n][i]<<(j+1<n?' ':'\n');
        if(t) cout<<'\n';
    }
}
