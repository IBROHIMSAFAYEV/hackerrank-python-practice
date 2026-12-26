# HackerRank: Cards Permutation
import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def main():
    M = 10 ** 9 + 7
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    a = data[1:n + 1]
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % M
    used = [False] * (n + 1)
    for v in a:
        used[v] = True
    less = [0] * (n + 2)   # missing values < v
    for v in range(1, n + 1):
        less[v + 1] = less[v] + (0 if used[v] else 1)
    z = a.count(0)
    fz = fact[z]
    fz1 = fact[z - 1] if z else 0
    half = fz * ((M + 1) // 2) % M
    bit = [0] * (n + 1)
    ans = fz
    zeros = 0          # zeros to the right
    greater = 0        # sum over fixed values to the right of (missing greater)
    for i in range(n - 1, -1, -1):
        v = a[i]
        if v:
            c = 0
            k = v - 1
            while k:
                c += bit[k]
                k &= k - 1
            w = c * fz + less[v] * fz1 % M * zeros
            k = v
            while k <= n:
                bit[k] += 1
                k += k & -k
            greater += z - less[v]
        else:
            w = greater % M * fz1 + half * zeros
            zeros += 1
        ans = (ans + w % M * fact[n - 1 - i]) % M
    emit(str(ans))
main()
