// HackerRank: Fun With Series
// https://www.hackerrank.com/challenges/fun-with-series/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll; const ll P=1000000007;
ll pw(ll b,ll e,ll m){ ll r=1%m; b%=m; while(e){ if(e&1) r=(__int128)r*b%m; b=(__int128)b*b%m; e>>=1;} return r; }
int main(){
    ll a,b; int q; scanf("%lld %lld %d",&a,&b,&q);
    const int N=1000005; vector<ll> G(N+1,0),pre(N+1,1); vector<int> zc(N+1,0); G[1]=1;
    for(int i=2;i<=N;i++){ G[i]=(a*G[i-1]+b*G[i-2])%P; if(G[i]){pre[i]=pre[i-1]*G[i]%P;zc[i]=zc[i-1];} else {pre[i]=pre[i-1];zc[i]=zc[i-1]+1;} }
    vector<ll> bp(1005,1); ll t=1,w=1; for(int i=1;i<1005;i++){ bp[i]=t; w=w*b%P; t=t*w%P; }
    int C[3][1001]; memset(C,0,sizeof C);
    vector<ll> f={1,1};
    for(int n=2;n<=1001;n++){
        vector<ll> h(n+1,0);
        for(int k=0;k<=n;k++){
            if(k<n) h[k]=G[k+1]*f[k]%P;
            if(k>0) h[k]=(h[k]+(k<n?b*G[n-k-1]%P:1)*f[k-1])%P;
        }
        f=h; ll s[2]={0,0};
        for(int k=0;k<=n;k++){ int o=(k%4==1||k%4==2); s[o]=(s[o]+f[k]*bp[k])%P; }
        int p=n-1; for(int c=0;c<3;c++) C[c][p]=C[c][p-1];
        C[s[0]>s[1]?0:s[0]<s[1]?1:2][p]++;
    }
    while(q--){
        int ty; scanf("%d",&ty);
        if(ty==1){ int l,r; scanf("%d %d",&l,&r); printf("%d %d %d\n",C[0][r]-C[0][l-1],C[1][r]-C[1][l-1],C[2][r]-C[2][l-1]); }
        else{
            ll p,u,v; scanf("%lld %lld %lld",&p,&u,&v);
            if(zc[v]!=zc[u-1]){ puts("0"); continue; }
            ll e=(ll)((__int128)p*(p+1)*(p+2)/6%(P-1));
            // exponent of b taken modulo lambda-safe value: handle gcd(b,P-1)>1 with the exact exponent
            __int128 E=(__int128)p*(p+1)*(p+2)/6; (void)e;
            ll r=1,x=b%(P-1); while(E){ if(E&1) r=(__int128)r*x%(P-1); x=(__int128)x*x%(P-1); E>>=1; }
            ll phi=llabs((v-u+1)*(u+v-p-2))%(P-1);
            ll base=pre[v]*pw(pre[u-1],P-2,P)%P;
            printf("%lld\n",pw(base,(r+phi)%(P-1),P));
        }
    }
}
