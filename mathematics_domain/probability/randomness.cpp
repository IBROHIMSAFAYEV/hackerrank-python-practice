// HackerRank: Randomness
// https://www.hackerrank.com/challenges/randomness/problem

#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
// The string is random, so repeated substrings are short: count distinct
// substrings of length <= LM with a hash table, longer ones are all distinct.
const int LM = 10;
const unsigned SZ = 1u << 23;
static ull keyv[SZ];
static int cntv[SZ];
int n, q;
long long distinctCnt = 0;
char s[100005];
inline unsigned slot(ull k) {
    unsigned h = (unsigned)((k * 11400714819323198485ULL) >> 41);
    while (keyv[h] && keyv[h] != k) h = (h + 1) & (SZ - 1);
    keyv[h] = k;
    return h;
}
void upd(int p, int d) {
    for (int i = max(0, p - LM + 1); i <= p; i++) {
        ull k = 0;
        for (int j = i; j < n && j < i + LM; j++) {
            k = k * 27 + (s[j] - 'a' + 1);
            if (j >= p) {
                unsigned h = slot(k);
                if (d > 0) { if (cntv[h]++ == 0) distinctCnt++; }
                else { if (--cntv[h] == 0) distinctCnt--; }
            }
        }
    }
}
int main() {
    if (scanf("%d %d %100000s", &n, &q, s) != 3) return 0;
    for (int i = 0; i < n; i++) {
        ull k = 0;
        for (int j = i; j < n && j < i + LM; j++) {
            k = k * 27 + (s[j] - 'a' + 1);
            if (cntv[slot(k)]++ == 0) distinctCnt++;
        }
    }
    long long rest = 0;
    if (n > LM) rest = (long long)(n - LM) * (n - LM + 1) / 2;
    while (q--) {
        int p; char c;
        if (scanf("%d %c", &p, &c) != 2) break;
        p--;
        if (s[p] != c) {
            upd(p, -1);
            s[p] = c;
            upd(p, 1);
        }
        printf("%lld\n", distinctCnt + rest);
    }
}
