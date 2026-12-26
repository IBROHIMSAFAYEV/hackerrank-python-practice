# HackerRank: Arithmetic Expressions

n = int(input())
a = list(map(int, input().split()))
par = [{a[0] % 101: None}]
end = 0
for i in range(1, n):
    cur = par[-1]
    if 0 in cur:
        break
    nx = {}
    x = a[i]
    for r in cur:
        nx.setdefault((r * x) % 101, (r, '*'))
        nx.setdefault((r + x) % 101, (r, '+'))
        nx.setdefault((r - x) % 101, (r, '-'))
    par.append(nx)
ops = ['*'] * n
r = 0
for i in range(len(par) - 1, 0, -1):
    r, ops[i] = par[i][r]
out = [str(a[0])]
for i in range(1, n):
    out.append(ops[i])
    out.append(str(a[i]))
print(''.join(out))
