// HackerRank: Zombie March
// https://www.hackerrank.com/challenges/zombie-march/problem

#include <bits/stdc++.h>
using namespace std;
int main() {
    int t;
    scanf("%d", &t);
    while (t--) {
        int n, m, k;
        scanf("%d %d %d", &n, &m, &k);
        vector<int> u(m), v(m), st(n + 1, 0);
        for (int i = 0; i < m; i++) {
            scanf("%d %d", &u[i], &v[i]);
            st[u[i]+1]++; st[v[i]+1]++;
        }
        vector<double> x(n), y(n), inv(n);
        for (int i = 0; i < n; i++) scanf("%lf", &x[i]);
        for (int i = 0; i < n; i++) { inv[i] = st[i+1] ? 1.0 / st[i+1] : 0; st[i+1] += st[i]; }
        vector<int> to(2 * m), p(st.begin(), st.end() - 1);
        for (int i = 0; i < m; i++) { to[p[u[i]]++] = v[i]; to[p[v[i]]++] = u[i]; }
        vector<double> w(n);
        auto f = [&](vector<double> &a, vector<double> &b) {
            for (int i = 0; i < n; i++) w[i] = a[i] * inv[i];
            for (int i = 0; i < n; i++) {
                if (st[i] == st[i+1]) { b[i] = a[i]; continue; }
                double s = 0;
                for (int j = st[i]; j < st[i+1]; j++) s += w[to[j]];
                b[i] = s;
            }
        };
        clock_t T0 = clock();
        vector<double> z(n);
        // iterate in double steps (parity preserved) until convergence
        while (k >= 2) {
            f(x, y); f(y, z);
            k -= 2;
            double d = 0;
            for (int i = 0; i < n; i++) d = max(d, fabs(z[i] - x[i]));
            x.swap(z);
            if (d < 1e-7 || clock() - T0 > 0.33 * CLOCKS_PER_SEC) { k &= 1; break; }
        }
        if (k & 1) { f(x, y); x.swap(y); }
        sort(x.rbegin(), x.rend());
        for (int i = 0; i < 5; i++) printf("%d%c", (int)floor(x[i] + 0.5), i < 4 ? ' ' : '\n');
    }
}
