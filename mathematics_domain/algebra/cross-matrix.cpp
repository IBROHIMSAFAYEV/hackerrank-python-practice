// HackerRank: Cross Matrix
// https://www.hackerrank.com/challenges/cross-matrix/problem

#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
const ll P=1000000007;
int n;
typedef vector<vector<ll>> V;
// number of all-one rectangles with bottom-right corner at each cell
V br(const vector<string>&g){
    V r(n,vector<ll>(n,0)); vector<int> h(n,0);
    for(int i=0;i<n;i++){
        vector<int> st; vector<ll> s(n,0);
        for(int j=0;j<n;j++){
            h[j]=g[i][j]=='1'?h[j]+1:0;
            while(!st.empty()&&h[st.back()]>=h[j]) st.pop_back();
            int p=st.empty()?-1:st.back();
            s[j]=(p<0?0:s[p])+(ll)h[j]*(j-p);
            st.push_back(j); r[i][j]=s[j];
        }
    }
    return r;
}
int main(){
    cin>>n; vector<string> g(n);
    for(auto&s:g){ s=""; while((int)s.size()<n){string t; if(!(cin>>t)) break; s+=t;} }
    auto fh=[&](vector<string> x){for(auto&s:x) reverse(s.begin(),s.end()); return x;};
    auto fv=[&](vector<string> x){reverse(x.begin(),x.end()); return x;};
    auto vh=[&](V x){for(auto&s:x) reverse(s.begin(),s.end()); return x;};
    auto vv=[&](V x){reverse(x.begin(),x.end()); return x;};
    V BR=br(g), BL=vh(br(fh(g))), TR=vv(br(fv(g))), TL=vv(vh(br(fh(fv(g)))));
    ll ans=0;
    for(int a=0;a<2;a++) for(int b=0;b<2;b++){
        V D(n+2,vector<ll>(n+2,0));
        for(int i=0;i<n;i++) for(int j=0;j<n;j++){
            D[i][j]+=TL[i][j]; D[i][j+1-b]-=TR[i][j];
            D[i+1-a][j]-=BL[i][j]; D[i+1-a][j+1-b]+=BR[i][j];
        }
        ll s=0;
        for(int i=0;i<n;i++) for(int j=0;j<n;j++){
            if(i) D[i][j]+=D[i-1][j];
            if(j) D[i][j]+=D[i][j-1];
            if(i&&j) D[i][j]-=D[i-1][j-1];
            ll c=((D[i][j]%P)+P)%P; s=(s+c*c)%P;
        }
        ans+=((a+b)&1)?P-s:s;
    }
    ll R=0; for(auto&r:BR) for(ll x:r) R=(R+x)%P;
    // sum over rectangles of T(w)*T(h)
    vector<ll> p1(n+1,0),p2(n+1,0);
    for(int i=0;i<n;i++){p1[i+1]=p1[i]+i;p2[i+1]=p2[i]+(ll)i*i;}
    ll sub=0; vector<int> h(n,0);
    for(int i=0;i<n;i++){
        vector<int> st; vector<array<ll,3>> s(n);
        for(int j=0;j<n;j++){
            h[j]=g[i][j]=='1'?h[j]+1:0;
            while(!st.empty()&&h[st.back()]>=h[j]) st.pop_back();
            int p=st.empty()?-1:st.back();
            ll G=(ll)h[j]*(h[j]+1)*(h[j]+2)/6%P;
            array<ll,3> q; if(p<0) q={0,0,0}; else q=s[p];
            q[0]=(q[0]+G*(j-p))%P; q[1]=(q[1]+G*(p1[j+1]-p1[p+1]))%P; q[2]=(q[2]+G*((p2[j+1]-p2[p+1])%P))%P;
            s[j]=q; st.push_back(j);
            // w=j+1-l ; T(w)=((j+1-l)(j+2-l))/2
            ll A=(ll)(j+1)*(j+2)%P, B=2*j+3;
            sub=(sub+A*q[0]-B*q[1]%P+q[2]+P)%P;
        }
    }
    sub=(sub%P+P)%P;  // twice the sum = 2*sum
    ans=(ans-sub+R)%P; ans=(ans+P)%P;
    cout<<ans<<endl;
}
