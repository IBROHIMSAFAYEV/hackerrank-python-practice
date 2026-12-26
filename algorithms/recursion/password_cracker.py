# HackerRank: Password Cracker

for _ in range(int(input())):
    input()
    ps = input().split()
    s = input().strip()
    n = len(s)
    nxt = [None] * (n + 1)
    nxt[n] = ''
    for i in range(n - 1, -1, -1):
        for p in ps:
            if s.startswith(p, i) and nxt[i + len(p)] is not None:
                nxt[i] = p
                break
    if nxt[0] is None:
        print('WRONG PASSWORD')
    else:
        out = []
        i = 0
        while i < n:
            out.append(nxt[i])
            i += len(nxt[i])
        print(' '.join(out))
