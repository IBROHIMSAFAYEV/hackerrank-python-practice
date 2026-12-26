# HackerRank: Super Functional Strings

import os, sys
def emit(text):
    p = os.environ.get('OUTPUT_PATH')
    if p:
        with open(p, 'w') as f:
            f.write(text + '\n')
    else:
        print(text)
def sa_is(s, upper):
    n = len(s)
    if n == 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1] if s[0] < s[1] else [1, 0]
    sa = [0] * n
    ls = [False] * n
    for i in range(n - 2, -1, -1):
        ls[i] = ls[i + 1] if s[i] == s[i + 1] else s[i] < s[i + 1]
    sum_l = [0] * (upper + 2)
    sum_s = [0] * (upper + 2)
    for i in range(n):
        if not ls[i]:
            sum_s[s[i]] += 1
        else:
            sum_l[s[i] + 1] += 1
    for i in range(upper + 1):
        sum_s[i] += sum_l[i]
        if i < upper:
            sum_l[i + 1] += sum_s[i]

    def induce(lms):
        for i in range(n):
            sa[i] = -1
        buf = sum_s[:]
        for d in lms:
            if d == n:
                continue
            sa[buf[s[d]]] = d
            buf[s[d]] += 1
        buf = sum_l[:]
        sa[buf[s[n - 1]]] = n - 1
        buf[s[n - 1]] += 1
        for i in range(n):
            v = sa[i]
            if v >= 1 and not ls[v - 1]:
                c = s[v - 1]
                sa[buf[c]] = v - 1
                buf[c] += 1
        buf = sum_l[:]
        for i in range(n - 1, -1, -1):
            v = sa[i]
            if v >= 1 and ls[v - 1]:
                c = s[v - 1] + 1
                buf[c] -= 1
                sa[buf[c]] = v - 1

    lms_map = [-1] * (n + 1)
    lms = []
    for i in range(1, n):
        if not ls[i - 1] and ls[i]:
            lms_map[i] = len(lms)
            lms.append(i)
    m = len(lms)
    induce(lms)
    if m:
        sorted_lms = [v for v in sa if lms_map[v] != -1]
        rec_s = [0] * m
        rec_upper = 0
        rec_s[lms_map[sorted_lms[0]]] = 0
        for i in range(1, m):
            l = sorted_lms[i - 1]
            r = sorted_lms[i]
            end_l = lms[lms_map[l] + 1] if lms_map[l] + 1 < m else n
            end_r = lms[lms_map[r] + 1] if lms_map[r] + 1 < m else n
            same = True
            if end_l - l != end_r - r:
                same = False
            else:
                while l < end_l:
                    if s[l] != s[r]:
                        break
                    l += 1
                    r += 1
                if l == n or s[l] != s[r]:
                    same = False
            if not same:
                rec_upper += 1
            rec_s[lms_map[sorted_lms[i]]] = rec_upper
        rec_sa = sa_is(rec_s, rec_upper)
        induce([lms[x] for x in rec_sa])
    return sa


def lcp_array(s, sa):
    n = len(s)
    rnk = [0] * n
    for i in range(n):
        rnk[sa[i]] = i
    lcp = [0] * n  # lcp[i] = lcp(sa[i-1], sa[i])
    h = 0
    for i in range(n):
        if h > 0:
            h -= 1
        r = rnk[i]
        if r == 0:
            h = 0
            continue
        j = sa[r - 1]
        while i + h < n and j + h < n and s[i + h] == s[j + h]:
            h += 1
        lcp[r] = h
    return lcp, rnk
M = 10 ** 9 + 7
def main():
    data = sys.stdin.read().split()[1:]
    N = max(map(len, data))
    P = []
    pw = [1] * (N + 1)
    for d in range(27):
        acc = [0] * (N + 1)
        c = 0
        for x in range(1, N + 1):
            c = (c + pw[x]) % M
            acc[x] = c
            pw[x] = pw[x] * x % M
        P.append(acc)
    out = []
    for t in data:
        s = [ord(c) - 97 for c in t]
        n = len(s)
        sa = sa_is(s, 25)
        lcp, rnk = lcp_array(s, sa)
        ans = 0
        order = []   # letters by next occurrence
        nx = [n] * 26
        for i in range(n - 1, -1, -1):
            c = s[i]
            nx[c] = i
            if c in order:
                order.remove(c)
            order.insert(0, c)
            low = lcp[rnk[i]]
            k = len(order)
            for d in range(k):
                a = nx[order[d]] - i          # lengths a+1 .. b have d+1 distinct
                b = nx[order[d + 1]] - i if d + 1 < k else n - i
                if a < low:
                    a = low
                if a < b:
                    ans += P[d + 1][b] - P[d + 1][a]
        out.append(str(ans % M))
    emit('\n'.join(out))
main()
