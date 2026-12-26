# HackerRank: Prime Digit Sums

M = 10**9 + 7
P = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43}

def ds(x):
    return sum(map(int, str(x)))

def good(x):
    return ds(x) in P and ds(x // 10) in P and ds(x % 1000) in P

# automaton over the last four digits gives the first terms
cur = {x: 1 for x in range(1000, 10000) if good(x)}
s = [0, 9, 90, sum(1 for x in range(100, 1000) if ds(x) in P)]
for n in range(4, 40):
    s.append(sum(cur.values()) % M)
    nxt = {}
    for x, w in cur.items():
        for c in range(10):
            y = x % 1000 * 10 + c
            if good(y) and ds(x) + c in P:
                nxt[y] = nxt.get(y, 0) + w
    cur = nxt
# the sequence satisfies a short linear recurrence
for n in range(40, 400001):
    s.append((4 * s[n - 5] + 2 * s[n - 6] - 2 * s[n - 10]) % M)
for _ in range(int(input())):
    print(s[int(input())])
