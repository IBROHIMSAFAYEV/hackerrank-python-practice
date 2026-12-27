// HackerRank: Teleporters
// https://www.hackerrank.com/challenges/teleporters/problem

#include <bits/stdc++.h>
using namespace std;
const int X=100005;
int n,m,A[X],par[X],dep[X],sz[X],hv[X],top_[X],pos[X],at[X];vector<int>g[X];
int ch[X][2],f[X],s[X];
bool isr(int x){return !f[x]||(ch[f[x]][0]!=x&&ch[f[x]][1]!=x);}
void up(int x){s[x]=1+s[ch[x][0]]+s[ch[x][1]];}
void rot(int x){int y=f[x],z=f[y],k=ch[y][1]==x;if(!isr(y))ch[z][ch[z][1]==y]=x;f[x]=z;ch[y][k]=ch[x][!k];if(ch[x][!k])f[ch[x][!k]]=y;ch[x][!k]=y;f[y]=x;up(y);up(x);}
void splay(int x){while(!isr(x)){int y=f[x],z=f[y];if(!isr(y))rot(((ch[y][1]==x)==(ch[z][1]==y))?y:x);rot(x);}}
void access(int x){int u=x;for(int y=0;x;y=x,x=f[x]){splay(x);ch[x][1]=y;up(x);}splay(u);}
int anc(int v,int k){if(k>=dep[v])return 1;while(true){int t=top_[v];int d=dep[v]-dep[t];if(k<=d)return at[pos[v]-k];k-=d+1;v=par[t];}}
int main(){scanf("%d %d",&n,&m);for(int i=1;i<=n;i++)scanf("%d",A+i);for(int i=1;i<n;i++){int a,b;scanf("%d %d",&a,&b);g[a].push_back(b);g[b].push_back(a);}
vector<int>o={1};for(size_t i=0;i<o.size();i++){int u=o[i];for(int v:g[u])if(v!=par[u]){par[v]=u;dep[v]=dep[u]+1;o.push_back(v);}}
for(int i=n-1;i>=0;i--){int u=o[i];sz[u]++;int p=par[u];if(p){sz[p]+=sz[u];if(!hv[p]||sz[u]>sz[hv[p]])hv[p]=u;}}
int c=0;for(int u:o)if(u==1||hv[par[u]]!=u)for(int v=u;v;v=hv[v]){top_[v]=u;pos[v]=c;at[c++]=v;}
for(int i=1;i<=n;i++){s[i]=1;if(i!=1)f[i]=anc(i,A[i]);}
while(m--){int t,v;scanf("%d %d",&t,&v);if(t==1){int x;scanf("%d",&x);if(v==1)continue;access(v);int l=ch[v][0];if(l){f[l]=0;ch[v][0]=0;up(v);}f[v]=anc(v,x);}
else{access(v);printf("%d\n",s[v]-1);}}}
