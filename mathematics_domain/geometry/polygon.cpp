// HackerRank: Polygon
// https://www.hackerrank.com/challenges/polygon/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int sg(ll v){ return (v>0)-(v<0); }
struct E{ int x,y,id,s; };
int main(){
    int n,q; scanf("%d %d",&n,&q);
    vector<pair<int,int>> p(n);
    vector<int> ys;
    for(auto&a:p){ scanf("%d %d",&a.first,&a.second); a.first*=2; a.second*=2; ys.push_back(a.second); }
    sort(p.begin(),p.end()); sort(ys.begin(),ys.end());
    vector<E> ev;
    for(int id=0;id<q;id++){
        int m; scanf("%d",&m);
        vector<ll> X(m),Y(m);
        for(int i=0;i<m;i++){ scanf("%lld %lld",&X[i],&Y[i]); X[i]*=2; Y[i]*=2; }
        ll ar=0;
        for(int i=0;i<m;i++){ int j=(i+1)%m; ar+=X[i]*Y[j]-X[j]*Y[i]; }
        int o=ar<0?1:-1;
        // grow the polygon by half a unit so that the border counts as inside
        vector<int> U(m),V(m);
        for(int i=0;i<m;i++){
            int j=(i+1)%m,k=(i+m-1)%m;
            U[i]=X[i]+o*(-sg(Y[j]-Y[i])-sg(Y[i]-Y[k]));
            V[i]=Y[i]+o*(sg(X[j]-X[i])+sg(X[i]-X[k]));
        }
        for(int i=0;i<m;i++){
            int j=(i+1)%m;
            if(X[i]!=X[j]){ ev.push_back({U[j],V[i],id,o}); ev.push_back({U[i],V[i],id,-o}); }
        }
    }
    sort(ev.begin(),ev.end(),[](const E&a,const E&b){ return a.x<b.x; });
    vector<int> t(n+2,0);
    vector<ll> r(q,0);
    size_t k=0;
    for(auto&e:ev){
        while(k<p.size()&&p[k].first<e.x){
            int i=lower_bound(ys.begin(),ys.end(),p[k].second)-ys.begin()+1;
            for(;i<=n;i+=i&-i) t[i]++;
            k++;
        }
        int i=lower_bound(ys.begin(),ys.end(),e.y)-ys.begin();
        ll s=0;
        for(;i>0;i-=i&-i) s+=t[i];
        r[e.id]+=e.s*s;
    }
    for(ll v:r) printf("%lld\n",v);
}
