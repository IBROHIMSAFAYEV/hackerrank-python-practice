// HackerRank: Introduction to Algebra
// https://www.hackerrank.com/challenges/introduction-to-algebra/problem

#include <bits/stdc++.h>
using namespace std;
int t[128][128];
int main(){
    int T; scanf("%d",&T);
    while(T--){
        int n; scanf("%d",&n); for(int i=0;i<n;i++) for(int j=0;j<n;j++) scanf("%d",&t[i][j]);
        bool R=true,C=true,S=true,K=true,AB=true,I=true; int id=0;
        for(int i=0;i<n;i++){
            vector<char> r(n,0),c(n,0); bool e=true;
            for(int j=0;j<n;j++){
                if(r[t[i][j]]++) R=false; if(c[t[j][i]]++) C=false;
                if(t[i][j]!=j||t[j][i]!=j) e=false;
                if(t[i][j]!=t[j][i]) AB=false;
            }
            if(e) id++; if(t[i][i]!=i) I=false;
        }
        for(int x=0;x<n;x++) for(int y=0;y<n;y++) for(int z=0;z<n;z++){
            int w=t[x][t[y][z]];
            if(w!=t[t[x][y]][z]) S=false;
            if(w!=t[t[x][y]][t[x][z]]) K=false;
        }
        int s=0; bool Q=R&&C;
        if(Q) s+=1; if(Q&&id==1) s+=2; if(S) s+=4; if(S&&id==1) s+=8;
        if(S&&id==1&&Q){ s+=16; if(AB) s+=32; }
        if(K&&R){ s+=64; if(I) s+=128; }
        printf("%d\n",s);
    }
}
