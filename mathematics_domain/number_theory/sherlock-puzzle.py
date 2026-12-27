# HackerRank: Sherlock Puzzle
# https://www.hackerrank.com/challenges/sherlock-puzzle/problem

def main():
    k, s = input().split()
    k = int(k)
    n = len(s)
    P = [0]
    c = 0
    for ch in s:
        c += 3 if ch == '1' else -2
        P.append(c)
    if c >= 0:
        print(n * k)
        return
    T = -c
    mx = max(P[1:])
    mn = min(P)
    # last[v-mn] = largest r with P[r] >= v
    last = [0] * (max(P) - mn + 1)
    for r in range(1, n + 1):
        last[P[r] - mn] = r
    for v in range(len(last) - 2, -1, -1):
        if last[v + 1] > last[v]:
            last[v] = last[v + 1]
    best = 0
    for i in range(n):
        d = mx - P[i]
        if d < 0:
            continue
        q = d // T
        if q > k - 1:
            q = k - 1
        l = q * n + last[P[i] + q * T - mn] - i
        if l > best:
            best = l
    print(best)
main()
