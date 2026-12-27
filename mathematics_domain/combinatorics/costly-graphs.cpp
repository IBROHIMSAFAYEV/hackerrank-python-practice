// HackerRank: Costly Graphs
// https://www.hackerrank.com/challenges/costly-graphs/problem

#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ll;const ll P=1005060097;
ll pw(ll b,ll e){ll r=1;b%=P;while(e){if(e&1)r=r*b%P;b=b*b%P;e>>=1;}return r;}
ll G;
void ntt(vector<ll>&a,bool inv){int n=a.size();for(int i=1,j=0;i<n;i++){int b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j)swap(a[i],a[j]);}
for(int l=2;l<=n;l<<=1){ll w=pw(G,(P-1)/l);if(inv)w=pw(w,P-2);vector<ll>t(l/2);t[0]=1;for(int i=1;i<l/2;i++)t[i]=t[i-1]*w%P;
for(int i=0;i<n;i+=l)for(int j=0;j<l/2;j++){ll u=a[i+j],v=a[i+j+l/2]*t[j]%P;a[i+j]=u+v>=P?u+v-P:u+v;a[i+j+l/2]=u>=v?u-v:u+P-v;}}
if(inv){ll x=pw(n,P-2);for(auto&y:a)y=y*x%P;}}
int main(){for(G=2;;G++){bool ok=1;for(ll q:{2,3,71})if(pw(G,(P-1)/q)==1)ok=0;if(ok)break;}
const int X=200005;vector<ll>F(X),I(X);F[0]=1;for(int i=1;i<X;i++)F[i]=F[i-1]*i%P;I[X-1]=pw(F[X-1],P-2);for(int i=X-1;i;i--)I[i-1]=I[i]*i%P;
int T;scanf("%d",&T);while(T--){ll N;int K;scanf("%llu %d",&N,&K);ll n=N-1;
vector<ll>a(K+1),b(K+1);for(int i=0;i<=K;i++){a[i]=i&1?(P-I[i]):I[i];b[i]=pw(i,K)*I[i]%P;}
vector<ll>s(K+1,0);if(K<=64){for(int i=0;i<=K;i++)for(int j=0;i+j<=K;j++)s[i+j]=(s[i+j]+a[i]*b[j])%P;}
else{int z=1;while(z<2*K+1)z<<=1;a.resize(z);b.resize(z);ntt(a,0);ntt(b,0);for(int i=0;i<z;i++)a[i]=a[i]*b[i]%P;ntt(a,1);for(int i=0;i<=K;i++)s[i]=a[i];}
ll r=0,ff=1,p2=pw(2,n),h=(P+1)/2;for(int j=0;j<=K&&(ll)j<=n;j++){r=(r+s[j]*ff%P*p2)%P;ff=ff*((n-j)%P)%P;p2=p2*h%P;}
ll e=n?(n%2?(n-1)/2*n:n/2*(n-1)):0;
printf("%llu\n",r*(N%P)%P*pw(2,e)%P);}}
