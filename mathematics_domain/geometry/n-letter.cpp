// HackerRank: The Letter N
// https://www.hackerrank.com/challenges/n-letter/problem

#include <bits/stdc++.h>
using namespace std;
int R[2318][2318];
int main(){
    int n; scanf("%d",&n);
    vector<int> x(n),y(n);
    for(int i=0;i<n;i++) scanf("%d %d",&x[i],&y[i]);
    const double PI=acos(-1.0), E=1e-11;
    for(int i=0;i<n;i++){
        vector<pair<double,int>> v;
        for(int j=0;j<n;j++) if(j!=i) v.push_back({atan2((double)(y[j]-y[i]),(double)(x[j]-x[i])),j});
        sort(v.begin(),v.end());
        int m=v.size();
        vector<double> w(2*m);
        for(int k=0;k<m;k++){ w[k]=v[k].first-2*PI; w[k+m]=v[k].first; }
        int a=0,b=0;
        for(int k=0;k<m;k++){
            double t=v[k].first;
            while(a<2*m && w[a]<t-PI/2-E) a++;
            while(b<2*m && w[b]<t-E) b++;
            R[i][v[k].second]=b-a;
        }
    }
    long long s=0;
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) s+=(long long)R[i][j]*R[j][i];
    printf("%lld\n",s);
}
