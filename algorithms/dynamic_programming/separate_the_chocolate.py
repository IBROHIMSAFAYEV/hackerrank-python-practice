# HackerRank: Separate the chocolate

import sys, os
def main():
    data = sys.stdin.read().split()
    m, n, k = int(data[0]), int(data[1]), int(data[2])
    g = data[3:3 + m]
    # broken profile: (colours, component labels, up-left colour, closed colour) -> polynomial in (#cells of colour 0), packed in an int
    W = 80
    if m == 0 or n == 0:
        return 1
    states = {((2,) * n, (0,) * n, 2, 2): 1}
    for i in range(m):
        for j in range(n):
            ch = g[i][j]
            opts = [c for c in (0, 1) if not (ch == 'T' and c == 1) and not (ch == 'D' and c == 0)]
            new = {}
            for (col, lab, ul, closed), poly in states.items():
                up = col[j]
                left = col[j - 1] if j else 2
                for c in opts:
                    if c == closed:
                        continue
                    if j and i and up == c and left == c and ul == c:
                        continue
                    nc = closed
                    l = list(lab)
                    if i and up != c:
                        # does up's component survive elsewhere in the profile?
                        lu = lab[j]
                        others = False
                        same = False
                        for q in range(n):
                            if q != j and col[q] == up:
                                others = True
                                if lab[q] == lu:
                                    same = True
                                    break
                        if not same:
                            if others:
                                continue
                            nc = up
                    if i and up == c:
                        x = l[j]
                        if left == c and l[j - 1] != x:
                            y = l[j - 1]
                            l = [x if z == y else z for z in l]
                    elif left == c:
                        l[j] = l[j - 1]
                    else:
                        l[j] = 99
                    mp = {0: 0}
                    for q in range(n):
                        z = l[q]
                        if z not in mp:
                            mp[z] = len(mp)
                        l[q] = mp[z]
                    nk = (col[:j] + (c,) + col[j + 1:], tuple(l), up if j + 1 < n else 2, nc)
                    v = poly << W if c == 0 else poly
                    if nk in new:
                        new[nk] += v
                    else:
                        new[nk] = v
            states = new
    tot = 0
    for (col, lab, ul, closed), poly in states.items():
        if len(set(l for c, l in zip(col, lab) if c == 0)) <= 1 and len(set(l for c, l in zip(col, lab) if c == 1)) <= 1:
            tot += poly
    res = 0
    mask = (1 << W) - 1
    for a in range(m * n + 1):
        if abs(2 * a - m * n) <= k:
            res += (tot >> (W * a)) & mask
    return res
r = str(main())
if 'OUTPUT_PATH' in os.environ:
    open(os.environ['OUTPUT_PATH'], 'w').write(r + '\n')
print(r)
