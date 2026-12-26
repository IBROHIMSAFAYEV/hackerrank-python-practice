# HackerRank: Save Humanity
import sys
def zf(s):
    n = len(s)
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        k = 0
        if i < r:
            k = z[i - l]
            if k > r - i:
                k = r - i
        while i + k < n and s[k] == s[i + k]:
            k += 1
        z[i] = k
        if i + k > r:
            l = i
            r = i + k
    return z
def main():
    data = sys.stdin.read().split()
    out = []
    for t in range(int(data[0])):
        p = data[1 + 2 * t]
        v = data[2 + 2 * t]
        n = len(p)
        m = len(v)
        if m > n:
            out.append('No Match!')
            continue
        f = zf(v + '#' + p)
        g = zf(v[::-1] + '#' + p[::-1])
        res = []
        # window p[i:i+m]; reversed window starts at n-(i+m) in reversed p
        for i in range(n - m + 1):
            if f[m + 1 + i] + g[m + 1 + n - i - m] >= m - 1:
                res.append(str(i))
        out.append(' '.join(res) if res else 'No Match!')
    print('\n'.join(out))
main()
