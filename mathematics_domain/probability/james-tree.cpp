// HackerRank: James Tree
// https://www.hackerrank.com/challenges/james-tree/problem

#include <bits/stdc++.h>
using namespace std;
const long long P = 1000000009LL;
int n;
vector<pair<int,int>> adj[5005];
long long sumd[5005];
void dfs(int u, int pa, long long d, int dep) {
    sumd[dep] += d;
    for (auto &e : adj[u]) if (e.first != pa)
        dfs(e.first, u, (d + e.second) % P, dep + 1);
}
long long pw(long long b, long long e) {
    long long r = 1;
    for (; e; e >>= 1, b = b * b % P) if (e & 1) r = r * b % P;
    return r;
}
int main() {
    scanf("%d", &n);
    for (int i = 1; i < n; i++) {
        int u, v, w;
        scanf("%d %d %d", &u, &v, &w);
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }
    // ordered pair (u,v) counts dist when u is the first deleted node of the path: prob 1/(edges+1)
    for (int i = 1; i <= n; i++) dfs(i, 0, 0, 0);
    long long r = 0;
    for (int d = 1; d < n; d++) r = (r + sumd[d] % P * pw(d + 1, P - 2)) % P;
    for (int i = 1; i <= n; i++) r = r * i % P;
    printf("%lld\n", r);
}
