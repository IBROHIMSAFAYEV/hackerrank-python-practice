# HackerRank: Play with words

def main():
    s = input().strip()
    n = len(s)
    d = [0] * n  # d[j]: longest palindromic subsequence of s[i..j]
    suf = [0] * n
    for i in range(n - 1, -1, -1):
        c = s[i]
        diag = 0
        last = d[i] = 1
        for j in range(i + 1, n):
            t = d[j]
            if s[j] == c:
                last = diag + 2
            elif t > last:
                last = t
            diag = t
            d[j] = last
        suf[i] = last
    print(max(d[i] * suf[i + 1] for i in range(n - 1)))

main()
