// HackerRank: Random Number Generator 1
// https://www.hackerrank.com/challenges/random-number-generator-1/problem

#include <bits/stdc++.h>
using namespace std;
static long double H[1000005];
int main() {
    for (int i = 1; i <= 1000000; i++) H[i] = H[i-1] + 1.0L / i;
    int t;
    scanf("%d", &t);
    while (t--) {
        int n;
        scanf("%d", &n);
        if (n == 1) { puts("0.0"); continue; }
        // optimal support is the k largest numbers, p_i = (1 - lambda/i)/2
        int lo = 2, hi = min(n, 2000);
        while (lo < hi) {
            int k = (lo + hi + 1) / 2;
            if ((k - 2) / (H[n] - H[n-k]) < n - k + 1) lo = k; else hi = k - 1;
        }
        long double k = lo, s = k * (2.0L * n - k + 1) / 2;
        long double e = (s - (k - 2) * (k - 2) / (H[n] - H[n-lo])) / 2 / (2.0L * n - 1);
        printf("%.12f\n", (double)e);
    }
}
