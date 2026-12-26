# HackerRank: Yet Another KMP Problem
def solve(x):
    ch = 'abcdefghijklmnopqrstuvwxyz'
    pres = [i for i in range(26) if x[i] > 0]
    if len(pres) == 1:
        return ch[pres[0]] * x[pres[0]]
    m = min(pres, key=lambda i: (x[i], i))
    if m != pres[0] or x[m] == 1:
        x[m] -= 1
        return ch[m] + ''.join(ch[i] * x[i] for i in range(26))
    a = ch[m]
    others = ''.join(ch[i] * x[i] for i in range(26) if i != m)
    left = x[m] - 2
    res = [a, a]
    for i in range(left):
        res.append(others[i])
        res.append(a)
    res.append(others[left:])
    return ''.join(res)

print(solve(list(map(int, input().split()))))
