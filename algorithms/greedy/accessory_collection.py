# HackerRank: Accessory Collection

import os, sys 
def solve(L, A, N, D):
        if D == 1: return A * L;
        B, R = (A - D + 1, L - N + 1)
        if B < 1: return 'SAD';
        lo, hi = (-(-R // B), (N - 1) // (D - 1))
        if lo > hi: return 'SAD';
        mid = (D - 2) * (2 * A - D + 1) // 2
        full = lambda x, k: x * mid + x * k * (2 * B - k + 1) // 2 + (R - k * x) * (B - k)
        f = lambda x: A * (N - 1 - (D - 2) * x) + full(x, R // x)
        while lo < hi: m = (lo + hi) // 2; lo, hi = ((m + 1, hi) if f(m) < f(m + 1) else (lo, m))
        return f(lo)
rows = sys.stdin.read().split('\n')[1:]
res = [str(solve(*map(int, r.split()))) for r in rows if r.strip()]
print('\n'.join(res), file=open(os.environ['OUTPUT_PATH'], 'w'))
