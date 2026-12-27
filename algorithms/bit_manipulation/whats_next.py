# HackerRank: What's Next?

for _ in range(int(input())):
    input()
    a = list(map(int, input().split()))
    z = a.pop() if len(a) % 2 == 0 else 0
    o = a.pop()
    p = a.pop() if a else 0
    if p == 0:
        a = [1]
    elif p == 1:
        a[-1] += 1
    else:
        a += [p - 1, 1]
    a.append(z + 1)
    if o > 1:
        a.append(o - 1)
    print(len(a))
    print(*a)
