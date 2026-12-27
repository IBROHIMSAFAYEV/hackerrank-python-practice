// HackerRank: The Bouncing Flying Ball
// https://www.hackerrank.com/challenges/the-bouncing-flying-ball/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int inv[205][205];
struct R{ll r,m;};
bool crt(R a,R b,R&o){ll g=__gcd(a.m,b.m);ll d=b.r-a.r;if(d%g)return false;ll m2=b.m/g;ll k=((d/g)%m2+m2)%m2*inv[m2][(a.m/g)%m2]%m2;o.m=a.m*m2;o.r=a.r+a.m*k;return true;}
int main(){for(int m=1;m<205;m++)for(int a=0;a<m;a++)for(int b=0;b<m;b++)if(a*b%m==1%m){inv[m][a]=b;break;}
int T;scanf("%d",&T);while(T--){int D[3],P[2][3],S[3],N;for(int&x:D)scanf("%d",&x);for(auto&q:P)for(int&x:q)scanf("%d",&x);for(int&x:S)scanf("%d",&x);scanf("%d",&N);
vector<R> t[2][3][101];
for(int w=0;w<2;w++)for(int i=0;i<3;i++)for(int d=-N;d<=N;d++){int m=2*D[i];set<int>sol;for(int s=0;s<m;s++){int x=((S[i]+d*s)%m+m)%m;if(x==P[w][i]%m||(x+P[w][i])%m==0)sol.insert(s);}
int g=__gcd(abs(d),m);int mm=m/g;for(int s:sol)if(s<mm)t[w][i][d+N].push_back({s,mm});}
ll c[2]={0,0};
for(int x=-N;x<=N;x++)for(int y=-N;y<=N;y++)for(int z=-N;z<=N;z++){int g=__gcd(__gcd(abs(x),abs(y)),abs(z));if(!g)continue;
ll best[2]={-1,-1};for(int w=0;w<2;w++)for(auto&a:t[w][0][x/g+N])for(auto&b:t[w][1][y/g+N]){R o;if(!crt(a,b,o))continue;for(auto&e:t[w][2][z/g+N]){R q;if(crt(o,e,q)&&(best[w]<0||q.r<best[w]))best[w]=q.r;}}
if(best[0]>=0&&(best[1]<0||best[0]<=best[1]))c[0]++;if(best[1]>=0&&(best[0]<0||best[1]<=best[0]))c[1]++;
}
printf("%lld %lld\n",c[0],c[1]);}}
