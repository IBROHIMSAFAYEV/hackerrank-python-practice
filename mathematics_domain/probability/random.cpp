// HackerRank: Random
// https://www.hackerrank.com/challenges/random/problem

#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, a, b;
    scanf("%d %d %d", &n, &a, &b);
    vector<double> v(n), w(n);
    double mean = 0;
    for (auto &x : v) { scanf("%lf", &x); mean += x; }
    mean /= n;
    // each random swap scales deviations from the mean by 1 - 2/(n-1)
    double f = pow(1 - 2.0 / (n - 1), a), C = n * (n - 1) / 2.0;
    for (auto &x : v) x = mean + (x - mean) * f;
    while (b--) {
        for (int i = 0; i < n; i++) {
            double s = (C - ((i + 1.0) * (n - i) - 1) - 1) * v[i];
            for (int j = 0; j < n; j++) s += min(min(i, j) + 1, n - max(i, j)) * v[j];
            w[i] = s / C;
        }
        v.swap(w);
    }
    double r = 0;
    for (int i = 0; i < n; i++) r += v[i] * ((i + 1.0) * (n - i) - 1);
    printf("%.6f\n", r / C);
}
