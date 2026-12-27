// HackerRank: Elastic rope
// https://www.hackerrank.com/challenges/elastic-rope/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n;
vector<ll> X,Y;
vector<double> an;
const double PI=acos(-1.0);
int sg(ll v){ return (v>0)-(v<0); }
ll cr(int p,int q,int r){ return (X[q]-X[p])*(Y[r]-Y[p])-(Y[q]-Y[p])*(X[r]-X[p]); }
bool onb(int p,int q,int r){
    return min(X[p],X[q])<=X[r]&&X[r]<=max(X[p],X[q])&&min(Y[p],Y[q])<=Y[r]&&Y[r]<=max(Y[p],Y[q]);
}
bool meet(int p,int q,int r,int s){
    int a=sg(cr(p,q,r)),b=sg(cr(p,q,s)),c=sg(cr(r,s,p)),d=sg(cr(r,s,q));
    if(a*b<0&&c*d<0) return true;
    return (!a&&onb(p,q,r))||(!b&&onb(p,q,s))||(!c&&onb(r,s,p))||(!d&&onb(r,s,q));
}
double del(int u,int v){
    double t=an[v]-an[u];
    while(t>PI) t-=2*PI;
    while(t<-PI) t+=2*PI;
    return t;
}
// is the segment free of the polygon interior and free of vertices in its interior
bool vis(int u,int v){
    if((u+1)%n==v||(v+1)%n==u) return true;
    ll dx=X[v]-X[u],dy=Y[v]-Y[u],L=dx*dx+dy*dy;
    for(int k=0;k<n;k++){
        ll d=dx*(X[k]-X[u])+dy*(Y[k]-Y[u]);
        if(cr(u,v,k)==0&&d>0&&d<L) return false;
    }
    ll mx=X[u]+X[v],my=Y[u]+Y[v];
    bool in=false;
    for(int i=0;i<n;i++){
        int j=(i+1)%n;
        if(sg(cr(u,v,i))*sg(cr(u,v,j))<0&&sg(cr(i,j,u))*sg(cr(i,j,v))<0) return false;
        bool A=2*Y[i]>my,B=2*Y[j]>my;
        if(A!=B){
            ll c=2*(X[j]-X[i])*(my-2*Y[i])-2*(Y[j]-Y[i])*(mx-2*X[i]);
            if(B?c>0:c<0) in=!in;
        }
    }
    return !in;
}
int main(){
    int a,b; cin>>n>>a>>b; a--; b--;
    X.resize(n); Y.resize(n);
    for(int i=0;i<n;i++) cin>>X[i]>>Y[i];
    // a point strictly inside the polygon
    double bw=-1,ox=0,oy=0;
    ll y0=*min_element(Y.begin(),Y.end()),y1=*max_element(Y.begin(),Y.end());
    for(ll r=y0;r<y1;r++){
        double y=r+0.5; vector<double> xs;
        for(int i=0;i<n;i++){
            int j=(i+1)%n;
            if((Y[i]>y)!=(Y[j]>y)) xs.push_back(X[i]+(y-Y[i])*(X[j]-X[i])/(double)(Y[j]-Y[i]));
        }
        sort(xs.begin(),xs.end());
        for(size_t i=0;i+1<xs.size();i+=2) if(xs[i+1]-xs[i]>bw){ bw=xs[i+1]-xs[i]; ox=(xs[i]+xs[i+1])/2; oy=y; }
    }
    an.resize(n);
    for(int i=0;i<n;i++) an[i]=atan2(Y[i]-oy,X[i]-ox);
    // states (vertex, winding), distances over the covering space of the exterior
    const int K=3,W=2*K+1;
    struct T{ int v,k; double w; };
    vector<vector<T>> g(n);
    for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(vis(u,v)){
        double w=hypot((double)(X[u]-X[v]),(double)(Y[u]-Y[v]));
        int k=(int)lround((an[u]+del(u,v)-an[v])/(2*PI));
        g[u].push_back({v,k,w}); g[v].push_back({u,-k,w});
    }
    vector<double> d(n*W,1e18); vector<int> pr(n*W,-1);
    priority_queue<pair<double,int>,vector<pair<double,int>>,greater<pair<double,int>>> q;
    d[a*W+K]=0; q.push({0,a*W+K});
    while(!q.empty()){
        auto t=q.top(); q.pop();
        int s=t.second; if(t.first>d[s]) continue;
        int u=s/W,k=s%W;
        for(auto&e:g[u]){
            int z=k+e.k; if(z<0||z>=W) continue;
            int o=e.v*W+z;
            if(t.first+e.w<d[o]){ d[o]=t.first+e.w; pr[o]=s; q.push({d[o],o}); }
        }
    }
    double res=0;
    for(int st=0;st<2;st++){
        double t=0; int i=a;
        while(i!=b){ int j=st?(i+n-1)%n:(i+1)%n; t+=del(i,j); i=j; }
        int k=(int)lround((an[a]+t-an[b])/(2*PI))+K;
        if(k<0||k>=W||d[b*W+k]>1e17) continue;
        int s=b*W+k; double L=d[s];
        vector<int> p;
        while(s!=-1){ p.push_back(s/W); s=pr[s]; }
        bool ok=set<int>(p.begin(),p.end()).size()==p.size();
        int m=(int)p.size()-1;
        for(int x=0;x<m&&ok;x++) for(int y=x+2;y<m&&ok;y++) if(meet(p[x],p[x+1],p[y],p[y+1])) ok=false;
        if(ok) res=max(res,L);
    }
    printf("%.10f\n",res);
}
